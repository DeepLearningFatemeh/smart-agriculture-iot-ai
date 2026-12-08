# پیاده‌سازی مرجع پروژه کشاورزی هوشمند گوجه‌فرنگی ـ نسخه سازگار با Python 3.7 / حوالی ۲۰۲۰

این بسته برای بازسازی فنی پروژه‌ای طراحی شده که موضوع آن جمع‌آوری تصویر، آموزش YOLOv3-Tiny، استقرار روی Raspberry Pi 4، خواندن سنسورها، پایش تنش آبی، پیش‌بینی عملکرد محصول و آماده‌سازی داده برای سم‌پاشی هدفمند است.

> **مرزبندی تاریخی:** در گفت‌وگو تأیید شده است که مدل تشخیص YOLOv3-Tiny و Raspberry Pi 4 بوده و آموزش روی PC و استنتاج روی Pi انجام می‌شده است. مستند فنی موجود نیز Raspberry Pi 4 Model B 4GB، Camera V2، DHT22، soil sensor v1.2، ADS1115، BH1750، NEO-6M، Raspbian Buster، Darknet، GTX 1660 Super 6GB و Ubuntu 18.04 را پیشنهاد می‌کند. نسخه دقیق Python، commit دقیق Darknet و شمار واقعی تصاویر پروژه تاریخی در سند مشخص نشده‌اند. نسخه‌های نرم‌افزاری این بسته baseline پیشنهادی سازگار با حوالی ۲۰۲۰ هستند، نه ادعای بازیابی نسخه‌های دقیق سیستم اصلی.

## ۱. مشخصات پایه مورد استفاده در کد

| بخش | انتخاب بازسازی |
|---|---|
| برد | Raspberry Pi 4 Model B، 4GB |
| OS روی Pi | Raspbian Buster |
| Python روی Pi | 3.7.3 (نسخه system در Buster) |
| PC آموزش | Ubuntu 18.04 LTS، RAM 16GB، CPU هم‌رده i5 نسل ۹ |
| Python روی PC | 3.7.6؛ از ۱۰ مارس ۲۰۲۰، 3.7.7 نیز قابل انتخاب بود |
| GPU آموزش | NVIDIA GTX 1660 Super 6GB |
| GPU stack | CUDA 10.1 + cuDNN 7.6، با driver سازگار |
| تشخیص | AlexeyAB Darknet + YOLOv3-Tiny |
| ورودی مدل | 416×416 |
| OpenCV | 4.2.0.32 روی PC؛ روی Pi در صورت استفاده از DNN، build سازگار ARM از OpenCV 4.2.x |
| دوربین | Raspberry Pi Camera Module V2، سنسور Sony IMX219، رابط CSI |
| کتابخانه دوربین | picamera 1.13 (legacy) |
| CNN/LSTM اختیاری | TensorFlow 2.1.0 / Keras داخلی |

**تفکیک وظایف:** Darknet (C/CUDA) آموزش YOLO را روی PC انجام می‌دهد. Python 3.7 ابزارهای دیتاست و orchestration، دریافت تصویر، سنسورها، ثبت IoT و اجرای inference از طریق OpenCV DNN را مدیریت می‌کند. TensorFlow 2.1 فقط برای دو ماژول اختیاری CNN تنش آبی و LSTM عملکرد محصول است؛ برای آموزش YOLO استفاده نمی‌شود.

## ۲. کلاس‌ها و دیتاست

کلاس‌ها مطابق مستند فنی پروژه:

| شناسه | نام در فایل obj.names | عنوان |
|---:|---|---|
| 0 | `aphid` | شته |
| 1 | `whitefly` | سفیدبالک |
| 2 | `caterpillar` | کرم/لارو برگ‌خوار |

این‌ها کلاس‌های فرضی منتخب برای بازسازی هستند. دیتاست اختصاصی هدف را `TomatoPest-3` می‌نامیم؛ این نام یک دیتاست آماده عمومی نیست. هدف ساخت مجموعه‌ای با ۳۰۰۰ تصویر از برگ/بوته گوجه‌فرنگی و Bounding Box صحیح برای هر آفت است.

| Split | نسبت | تعداد هدف |
|---|---:|---:|
| Train | ۷۰٪ | ۲۱۰۰ |
| Validation | ۱۵٪ | ۴۵۰ |
| Test | ۱۵٪ | ۴۵۰ |

سند فنی پروژه تقسیم ۷۰/۱۵/۱۵ را پیشنهاد می‌کند. برای ۳۰۰۰ تصویر، تعدادها از همین نسبت محاسبه شده‌اند. `IP102` دیتاست عمومی آفت‌های محصولات کشاورزی است، نه دیتاست اختصاصی گوجه‌فرنگی. فقط در صورت بررسی تصاویر و وجود برچسب مکانی معتبر برای آفت‌های مرتبط، از آن به‌عنوان داده مکمل استفاده کنید. اسم و ID کلاس‌های IP102 را بدون بازبینی به `obj.names` منتقل نکنید. `PlantVillage` عمدتاً طبقه‌بندی بیماری برگ است و جایگزین Bounding Box آفات در YOLO نیست.

### ساختار داده YOLO

```text
data/
  raw/
    images/
    labels/
  splits/
    images/train/  images/val/  images/test/
    labels/train/  labels/val/  labels/test/
    train.txt  valid.txt  test.txt
  obj.data
```

هر تصویر مانند `img001.jpg` باید فایل `img001.txt` داشته باشد. هر خط:

```text
class_id x_center y_center width height
```

مختصات نسبت به اندازه تصویر نرمال‌شده و بین صفر و یک هستند. عکس بدون آفت هم باید فایل txt خالی داشته باشد. برای هر حشره قابل مشاهده باید Bounding Box رسم شود؛ annotation ناقص، یادگیری را خراب می‌کند.

## ۳. جمع‌آوری تصویر

روی Raspberry Pi 4 با Camera V2:

```bash
python3 tools/collect_images.py --config configs/config.json --output data/raw/images --interval 3 --count 0
```

`count=0` یعنی تا فشردن Ctrl+C عکس ذخیره می‌کند. برای جمع‌آوری داده‌های متنوع، فاصله، زاویه، روز، نور، مرحله رشد و تراکم آفت را عوض کنید. اطلاعات گروه تصویربرداری/بوته/روز را در `groups.csv` نگه دارید؛ نمونه در `groups.csv.template` موجود است.

برچسب‌گذاری را با LabelImg یا CVAT در قالب YOLO انجام دهید. از یک عکس تکراری یا فریم نزدیک در یک ویدئو برای Train و Validation/Test به صورت جداگانه استفاده نکنید.

## ۴. اعتبارسنجی و split بدون نشت داده

```bash
python tools/validate_yolo.py --images data/raw/images --labels data/raw/labels --classes classes/obj.names
python tools/split_dataset.py --images data/raw/images --labels data/raw/labels --groups-csv groups.csv --output data/splits --seed 42
python tools/validate_yolo.py --images data/splits/images/train --labels data/splits/labels/train
python tools/validate_yolo.py --images data/splits/images/val --labels data/splits/labels/val
python tools/validate_yolo.py --images data/splits/images/test --labels data/splits/labels/test
python tools/create_darknet_lists.py --root data/splits --output data/splits
```

تقسیم پیش‌فرض اسکریپت ۷۰/۱۵/۱۵ است. `groups.csv` باید `filename,group_id` داشته باشد و عکس‌های یک بوته/روز/ویدئو را به یک group وصل کند. بعد از split، تعداد نمونه‌های هر کلاس در هر split را دستی بررسی کنید؛ split گروهی تضمین نمی‌کند که کلاس‌ها خودبه‌خود متوازن شوند.

## ۵. نصب نسخه‌های Python و کتابخانه‌ها

### PC آموزش (Ubuntu 18.04)

```bash
sudo apt update
sudo apt install -y build-essential git make cmake pkg-config
python3.7 --version   # هدف: Python 3.7.6 یا 3.7.7 در ۲۰۲۰
python3.7 -m pip install --upgrade 'pip<24' 'setuptools<58' wheel
python3.7 -m pip install -r requirements-pc-py37.txt
```

برای CNN/LSTM اختیاری:

```bash
python3.7 -m pip install -r requirements-ml-py37.txt
```

در PC با GPU، پیش‌نیاز CUDA 10.1 و cuDNN 7.6 را با درایور NVIDIA سازگار نصب کنید. وجود GTX 1660 Super 6GB به‌تنهایی نصب درست CUDA/cuDNN را تضمین نمی‌کند.

### Raspberry Pi 4 / Raspbian Buster

```bash
sudo apt update
sudo apt install -y python3-pip python3-dev python3-opencv python3-picamera i2c-tools git build-essential
python3 -m pip install --upgrade 'pip<24' 'setuptools<58' wheel
python3 -m pip install -r requirements-pi-py37.txt
```

در این بازسازی، Python سیستم Buster برابر 3.7.3 است. اگر از OpenCV DNN برای استنتاج استفاده می‌کنید، بررسی کنید OpenCV نصب‌شده دارای `cv2.dnn.readNetFromDarknet` باشد. بسته `opencv-python` تاریخی 4.2.0.32 wheel عمومی مناسب همه معماری‌های ARM را فراهم نمی‌کند؛ در صورت نیاز OpenCV 4.2.x را از سورس برای ARM و Python3 build کنید. راه دیگر، استفاده از باینری Darknet کامپایل‌شده روی خود Pi برای معماری ARM است.

`picamera2` مربوط به پشته دوربین جدیدتر است و در این نسخه تاریخی استفاده نشده است. در این کد `picamera==1.13` برای Camera Module V2 در Buster انتخاب شده است.

## ۶. ساخت cfg سه‌کلاسه YOLOv3-Tiny

Darknet را جداگانه دریافت کنید. به دلیل نامشخص بودن commit دقیق پروژه تاریخی، این مخزن کد Darknet را کپی نمی‌کند؛ از fork AlexeyAB استفاده کنید و برای بازسازی قابل تکرار، commit موردنظر را در پروژه خود ثبت کنید:

```bash
mkdir -p third_party
git clone https://github.com/AlexeyAB/darknet.git third_party/darknet
cd third_party/darknet
```

PC: در `Makefile` مقدارهای `GPU=1`, `CUDNN=1`, `OPENCV=1` را با توجه به نصب واقعی CUDA/cuDNN تنظیم و سپس:

```bash
make -j4
cd ../..
```

ابتدا cfg اصلی را مبنا قرار دهید:

```bash
python tools/make_tiny_cfg.py \
  --input third_party/darknet/cfg/yolov3-tiny.cfg \
  --output darknet/yolov3-tiny-tomato.cfg \
  --classes 3 --width 416 --height 416 \
  --max-batches 6000 --steps 4800,5400 \
  --hue 0.1 --saturation 1.5 --exposure 1.5 --jitter 0.2 --random-resize 1
```

تغییرهای مهم cfg:

در `[net]`:

```ini
width=416
height=416
random=1
angle=0
saturation=1.5
exposure=1.5
hue=0.1
max_batches=6000
steps=4800,5400
```

در هر دو بخش `[yolo]`:

```ini
classes=3
jitter=0.2
```

در `[convolutional]` بلافاصله قبل از هر `[yolo]`:

```ini
filters=24
```

زیرا `filters = 3 * (classes + 5) = 3 * 8 = 24`. YOLOv3-Tiny استاندارد دو head دارد؛ هر دو باید اصلاح شوند. پس از ساخت cfg، تعداد `[yolo]`ها و `filters`ها را کنترل کنید.

## ۷. Transfer Learning و آموزش YOLO

وزن عمومی YOLOv3-Tiny را دریافت کنید:

```bash
cd third_party/darknet
wget https://pjreddie.com/media/files/yolov3-tiny.weights
```

وزن‌های partial را از cfg اصلی و وزن کامل عمومی بسازید:

```bash
./darknet partial cfg/yolov3-tiny.cfg yolov3-tiny.weights yolov3-tiny.conv.15 15
cd ../..
```

فایل `data/obj.data` را از مثال بسازید و مسیرهای `train`, `valid`, `names`, `backup` را کنترل کنید:

```ini
classes=3
train=data/splits/train.txt
valid=data/splits/valid.txt
names=classes/obj.names
backup=backup/
```

اجرای آموزش:

```bash
python tools/train_darknet.py \
  --darknet third_party/darknet/darknet \
  --data data/obj.data \
  --cfg darknet/yolov3-tiny-tomato.cfg \
  --weights third_party/darknet/yolov3-tiny.conv.15
```

اسکریپت، خروجی Darknet را در `training_logs/` ذخیره می‌کند و `-map` را برای محاسبه mAP روی فایل Validation فعال می‌کند. سقف اولیه ۶۰۰۰ iteration است، نه الزاماً تعداد بهینه. Darknet معمولاً checkpointهای میانی و `last` را در مسیر backup می‌نویسد.

### کنترل overfitting / early stopping

- هر ارزیابی mAP را همراه iteration ثبت کنید.
- اگر mAP اعتبارسنجی در حدود ۵ ارزیابی متوالی بهبود معنادار نداشت یا افت کرد، آموزش را با Ctrl+C متوقف کنید؛ این روش از تکیه بر loss آموزش جلوگیری می‌کند.
- برای خلاصه‌کردن mAPهای ثبت‌شده در log و یافتن plateau:

```bash
python tools/analyze_training_log.py --log training_logs/darknet_YYYYMMDD_HHMMSS.log --patience 5
```

این ابزار فقط پیشنهاد توقف می‌دهد؛ در صورت توقف رشد Validation، آموزش را با Ctrl+C متوقف کنید. سپس همه checkpointهای ذخیره‌شده را با اسکریپت ارزیابی کنید:

```bash
python tools/evaluate_checkpoints.py \
  --darknet third_party/darknet/darknet \
  --data data/obj.data \
  --cfg darknet/yolov3-tiny-tomato.cfg \
  --weights-dir backup \
  --pattern '*.weights' \
  --output training_logs/checkpoint_map.csv
```

این اسکریپت هر checkpoint را روی Validation ارزیابی و بالاترین mAP@0.50 را گزارش می‌کند. Test مستقل را فقط یک بار پس از انتخاب checkpoint اجرا کنید؛ برای Test، یک کپی از `obj.data` بسازید که `valid` به `data/splits/test.txt` اشاره کند.

## ۸. نصب دوربین و سیم‌بندی سنسورها

### Camera Module V2

Pi را خاموش کنید، کابل فلت دوربین را در کانکتور CSI قرار دهید و جهت کنتاکت‌ها/قفل کانکتور را بررسی کنید. دوربین به GPIO وصل نمی‌شود. ابتدا با ابزارهای دوربین Buster مانند `raspistill` تصویر آزمایشی بگیرید؛ سپس در کد `camera.backend` را `picamera` قرار دهید.

### جدول سیم‌بندی (شماره فیزیکی)

| قطعه | اتصال به Pi4 |
|---|---|
| DHT22 VCC | pin 1 (3.3V) |
| DHT22 DATA | pin 7 (BCM GPIO4) |
| DHT22 GND | pin 6 |
| ADS1115 VDD/GND | pin 1 / pin 9 |
| ADS1115 SDA/SCL | pin 3 / pin 5 |
| ADS1115 ADDR | GND؛ آدرس 0x48 |
| Soil sensor v1.2 VCC/GND | pin 17 / pin 14، در صورت سازگاری ماژول با 3.3V |
| Soil AOUT | ADS1115 A0 |
| BH1750 VCC/GND | pin 1 / pin 9 |
| BH1750 SDA/SCL | pin 3 / pin 5، باس I2C مشترک |
| BH1750 ADDR | مطابق ماژول؛ معمولاً 0x23 |
| NEO-6M TX | pin 10 (GPIO15 / Pi RX) |
| NEO-6M RX | pin 8 (GPIO14 / Pi TX؛ برای خواندن GPS لازم نیست) |
| NEO-6M GND | pin 25 |
| Camera V2 | CSI ribbon connector |

برای DHT22 خام، Pull-up حدود ۴٫۷ تا ۱۰ کیلو اهم بین DATA و 3.3V لازم است؛ بعضی breakoutها مقاومت روی برد دارند. ADS1115 و BH1750 روی یک باس I2C کار می‌کنند ولی آدرس آن‌ها متفاوت است. برای NEO-6M ولتاژ تغذیه breakout و سطح منطقی UART را از مشخصات همان برد بررسی کنید.

**هشدار ۳٫۳ ولت:** GPIO رزبری‌پای تحمل ورودی ۵ ولت ندارد. ADS1115 اگر با VDD=3.3V تغذیه شود، ورودی A0 باید در محدوده مجاز GND تا VDD باشد؛ تنظیم PGA روی ±4.096V مجوز اعمال ۴ ولت به پایه نیست. زمین همه ماژول‌ها مشترک باشد.

فعال‌کردن I2C/UART:

```bash
sudo raspi-config
sudo i2cdetect -y 1
```

انتظار معمول: ADS1115 در `0x48` و BH1750 در `0x23`. برای UART، console login روی serial را غیرفعال و serial hardware را فعال کنید؛ پورت ممکن است `/dev/serial0` باشد.

## ۹. کالیبراسیون و خواندن سنسورها

در `configs/config.json` مقادیر زیر فقط placeholder هستند:

```json
"soil_dry_raw": 25000,
"soil_wet_raw": 12000
```

آن‌ها را با خواندن ADC در خاک خشک و خاک مرطوب همان مزرعه جایگزین کنید. درصد خروجی فقط تخمین نسبی رطوبت است، نه درصد حجمی آب (VWC) کالیبره‌شده. DHT22 دما/رطوبت هوا را می‌سنجد؛ BH1750 لوکس؛ NEO-6M مختصات و HDOP تقریبی را از NMEA می‌دهد.

## ۱۰. انتقال و اجرای مدل روی Pi4

فایل‌های زیر را از PC منتقل کنید:

- `darknet/yolov3-tiny-tomato.cfg`
- `classes/obj.names`
- وزن منتخب `.weights`

کد inference این بسته از OpenCV DNN و CPU استفاده می‌کند. خود OpenCV باید روی معماری ARM برای Python 3.7 و DNN build شده باشد. مسیر cfg و weights را در `configs/config.json` بررسی کنید.

```bash
python3 -m app.pipeline --config configs/config.json
```

برنامه هر ۵ ثانیه (قابل تنظیم) یک تصویر می‌گیرد، سنسورها را می‌خواند، YOLO را اجرا می‌کند و رویداد را ثبت می‌کند. عدد ۵ ثانیه فاصله نمونه‌برداری است؛ FPS یا زمان تضمین‌شده inference نیست. FPS واقعی را با سخت‌افزار و وزن منتخب اندازه‌گیری کنید.

خروجی‌ها:

- `runs/events.jsonl`: رویداد کامل، شامل تشخیص‌ها و سنسورها.
- `runs/events.csv`: جدول ساده رویدادها.
- `runs/annotated/`: تصاویر دارای کادر تشخیص.
- `runs/spray_review.csv`: صف نقاط نیازمند بازبینی انسانی.

## ۱۱. تنش آبی، CNN و سری زمانی

### هشدار اولیه سنسوری

`app/policy.py` اگر رطوبت خاک کمتر از آستانه تنظیم‌شده باشد هشدار بررسی تولید می‌کند. این **تشخیص قطعی تنش آب گیاه نیست**؛ به نوع خاک، محل سنسور، ریشه، آبیاری و کالیبراسیون وابسته است.

### CNN تصویر برگ

`training_pc/train_water_stress_cnn.py` از MobileNetV2 pretrained روی ImageNet برای طبقه‌بندی دودویی `healthy` / `water_stressed` استفاده می‌کند. این مدل جدا از YOLO است و تنها وقتی اجرا شود که داده برچسب‌خورده معتبر از آزمایش کنترل‌شده آب کافی/کم‌آبی داشته باشید.

ساختار:

```text
data/water_stress/train/healthy/
data/water_stress/train/water_stressed/
data/water_stress/val/healthy/
data/water_stress/val/water_stressed/
```

آموزش روی PC با TensorFlow 2.1:

```bash
python training_pc/train_water_stress_cnn.py --data data/water_stress --output weights/water_stress_mobilenetv2
```

### LSTM عملکرد محصول

`training_pc/train_yield_lstm.py` به داده هفتگی چندین چرخه کشت و برچسب وزن نهایی برداشت نیاز دارد. ستون‌های CSV در docstring اسکریپت ثبت شده‌اند. نمونه کم یا داده ساختگی برای ادعای پیش‌بینی معتبر کافی نیست. خروجی پیش‌بینی فقط در دامنه داده و شرایطی معتبر است که مدل با آن آموزش دیده باشد.

```bash
python training_pc/train_yield_lstm.py --csv data/yield_weekly.csv --output yield_model
python training_pc/predict_yield.py --csv data/current_cycle.csv --model yield_model/yield_lstm.h5 --scaler yield_model/feature_scaler.joblib
```

## ۱۲. آماده‌سازی سم‌پاشی هدفمند و GPS

`spray_review.csv` فقط رکورد بازبینی شامل زمان، کلاس آفت، confidence، کادر تصویر، مختصات و کیفیت GPS را ذخیره می‌کند. NEO-6M نقطه تقریبی دستگاه را ثبت می‌کند؛ از bounding box پیکسلی به‌تنهایی نمی‌توان مختصات دقیق حشره یا نازل را استخراج کرد. برای این کار به کالیبراسیون هندسی دوربین، ارتفاع/زاویه، موقعیت وسیله، سرعت و مکان نازل نیاز است.

در سند فنی پروژه، MOSFET logic-level روی پین فیزیکی ۱۱ (BCM GPIO17) برای کنترل اختیاری بار DC پیشنهاد شده است. این بسته عمداً فرمان پمپ/شیر را فعال نمی‌کند. پمپ نباید از GPIO یا ریل ۳٫۳/۵ ولت Pi تغذیه شود؛ منبع جدا، درایور مناسب، دیود محافظ بار القایی، فیوز، توقف اضطراری و تأیید انسانی ضروری هستند. یک تشخیص YOLO به‌تنهایی نباید فرمان سم‌پاشی بدهد.

## ۱۳. تست نرم‌افزاری

از ریشه پروژه:

```bash
python -m unittest discover -s tests -v
python -m compileall -q app tools training_pc
```

این تست‌ها منطق پایه را بررسی می‌کنند؛ به معنی تست روی Raspberry Pi، دوربین، سنسور واقعی یا ارزیابی مدل آموزش‌دیده نیستند.

## ۱۴. محدودیت‌های صریح

1. داخل ZIP دیتاست ۳۰۰۰ تصویری، وزن نهایی، فایل اصلی Darknet و checkpoint آموزش‌دیده قرار ندارد.
2. نام `TomatoPest-3` نام پیشنهادی مجموعه سفارشی است، نه عنوان یک دیتاست عمومی دانلودی.
3. نسخه دقیق Python، OpenCV و commit Darknet در سند پروژه تاریخی تثبیت نشده‌اند؛ نسخه‌های بالا baseline بازسازی‌اند.
4. اسکریپت‌ها نیازمند تست روی برد، دوربین و سنسورهای واقعی و کالیبراسیون هستند.
5. تشخیص تنش آبی، پیش‌بینی محصول و تصمیم سم‌پاشی فقط با داده واقعی و ارزیابی میدانی معتبر می‌شوند.
