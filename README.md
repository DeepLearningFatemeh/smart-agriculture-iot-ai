<!-- This README was generated from the supplied Word document. Image files are stored in assets/images/. -->


<h1 dir="rtl" align="right"><strong>مستندات</strong><strong> فنی پروژه کشاورزی هوشمند در سال </strong><strong>۲۰۲۰</strong></h1>

<p dir="rtl" align="right">پروژه جمع‌آوری تصویر و آموزش YOLOv3-Tiny  تا نصب دوربین، اتصال سنسورها، خواندن اطلاعات محیطی، تشخیص آفات روی Raspberry Pi 4 و در نهایت آماده‌سازی اطلاعات برای سم‌پاشی هدفمند.</p>

<p dir="rtl" align="right">هدف پروژه شامل تشخیص آفات، تنش آبی، پیش‌بینی عملکرد محصول و سم‌پاشی هدفمند  و به چالش‌هایی مثل تغییر ظاهر آفات، تغییر نور و فصل، کمبود داده برچسب‌خورده و دقت GPS وهمچنین CNN، سری زمانی و IoT شامل می شود.</p>

<p align="center"><img src="assets/images/image-17.jpg" alt="تصویر 1" /></p>

<h3 dir="rtl" align="right"><strong>  </strong><strong> Raspberry Pi 4 Model B – 4GB</strong></h3>

<p dir="rtl" align="right">پردازنده چهار هسته‌ای، حافظه ۴ گیگابایت و هدر ۴۰ پین GPIO. برای اجرای مدل Tiny و خواندن سنسورها</p>

<p align="center"><img src="assets/images/image-13.jpg" alt="تصویر 2" /></p>

<h3 dir="rtl" align="right"><strong>  </strong><strong> Raspberry Pi Camera Module V2</strong></h3>

<p dir="rtl" align="right">دوربین ۸ مگاپیکسلی با حسگر Sony IMX219 و اتصال CSI برای گرفتن تصاویر برگ و آفات</p>

<p align="center"><img src="assets/images/image-05.jpg" alt="تصویر 3" /></p>

<h3 dir="rtl" align="right"><strong>  </strong><strong> DHT22 / AM2302</strong></h3>

<p dir="rtl" align="right">اندازه‌گیری دما و رطوبت نسبی هوای اطراف گیاه.</p>

<p align="center"><img src="assets/images/image-29.jpg" alt="تصویر 4" /></p>

<h3 dir="rtl" align="right"><strong>  </strong><strong> Capacitive Soil Moisture Sensor v1.2</strong></h3>

<p dir="rtl" align="right">اندازه‌گیری رطوبت خاک به‌صورت خروجی آنالوگ؛ نسبت به حسگرهای مقاومتی ساده برای استفاده طولانی‌مدت در خاک</p>

<p dir="rtl" align="right"><strong>رزبری‌پای ورودی آنالوگ داخلی ندارد</strong><strong> ، </strong>یعنی GPIOهای آن برای تشخیص وضعیت دیجیتال طراحی شده‌اند و نمی‌توانیم مثلاً ولتاژ ۱٫۲ یا ۱٫۷ ولت را به‌عنوان یک مقدار اندازه‌گیری ‌شده مستقیماً از آن‌ها بخوانیم.</p>

<p dir="rtl" align="right">برای حل این مسئله از مبدل ADC استفاده می‌کنیم ADC) مخفف (Analog to Digital Converter است؛ یعنی مبدل آنالوگ به دیجیتال ، در این پروژه معادل این قطعه ADS1115  بود.</p>

<p align="center"><img src="assets/images/image-24.jpg" alt="تصویر 5" /></p>

<h3 dir="rtl" align="right"><strong>  </strong><strong>ADS1115</strong></h3>

<p dir="rtl" align="right">مبدل آنالوگ به دیجیتال ۱۶ بیتی با رابط I²C  چون Raspberry Pi ورودی آنالوگ مستقیم ندارد، برای خواندن خروجی سنسور رطوبت خاک به آن نیاز داریم.</p>

<p dir="rtl" align="right">سنسور رطوبت خاک را اندازه‌گیری می‌کند.</p>

<p dir="rtl" align="right">خروجی آن یک ولتاژ آنالوگ است.</p>

<p dir="rtl" align="right">ADS1115 ولتاژ را به عدد دیجیتال تبدیل می‌کند.</p>

<p dir="rtl" align="right">Raspberry Pi ‌ عدد را از طریق I²C دریافت می‌کند.</p>

<p dir="rtl" align="right">Python  با استفاده از کالیبراسیون، مقدار را به یک تخمین از درصد رطوبت تبدیل می‌کند.</p>

<p dir="rtl" align="right"><strong>نکته مهم</strong><strong>:</strong> عدد خام ADC خودش درصد رطوبت نیست. باید سنسور را در خاک خشک و خاک با رطوبت مشخص آزمایش کنیم و رابطه عدد ADC با رطوبت واقعی را کالیبره کنیم.</p>

<p align="center"><img src="assets/images/image-21.jpg" alt="تصویر 6" /></p>

<h3 dir="rtl" align="right"><strong>  </strong><strong> BH1750</strong></h3>

<p dir="rtl" align="right">اندازه‌گیری شدت نور محیط بر حسب Lux از طریق I²C</p>

<p align="center"><img src="assets/images/image-14.jpg" alt="تصویر 7" /></p>

<h3 dir="rtl" align="right"><strong>  </strong><strong> NEO-6M GPS</strong></h3>

<p dir="rtl" align="right">دریافت مختصات جغرافیایی و زمان برای ثبت موقعیت تقریبی مشاهده آفت</p>

<p align="center"><img src="assets/images/image-06.jpg" alt="تصویر 8" /></p>

<h3 dir="rtl" align="right"><strong> </strong><strong> Logic-Level MOSFET Driver</strong></h3>

<p dir="rtl" align="right">برای کنترل یک شیر برقی یا پمپ DC کم‌ولتاژ با منبع تغذیه جداگانه. این بخش اختیاری و مربوط به کنترل عملگر است، نه تشخیص آفت.</p>

<h3 dir="rtl" align="right"><strong>مشخصات</strong><strong> </strong><strong>کامپیوتر </strong><strong>برای </strong><strong>آموزش مدل</strong></h3>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">قطعه</th><th dir="auto" align="center">انتخاب پیشنهادی</th></tr>
<tr><td dir="auto" align="center">GPU</td><td dir="auto" align="center">NVIDIA GTX 1660 Super 6GB</td></tr>
<tr><td dir="auto" align="center">RAM</td><td dir="auto" align="center">16GB</td></tr>
<tr><td dir="auto" align="center">CPU</td><td dir="auto" align="center">Intel Core i5 نسل ۹ یا مشابه</td></tr>
<tr><td dir="auto" align="center">سیستم‌عامل</td><td dir="auto" align="center">Ubuntu 18.04 LTS</td></tr>
<tr><td dir="auto" align="center">چارچوب</td><td dir="auto" align="center">Darknet</td></tr>
<tr><td dir="auto" align="center">مدل</td><td dir="auto" align="center">YOLOv3-Tiny</td></tr>
<tr><td dir="auto" align="center">اندازه ورودی</td><td dir="auto" align="center">416×416</td></tr>
<tr><td dir="auto" align="center">روش اجرا روی Pi</td><td dir="auto" align="center">CPU inference</td></tr>
</table>


<h3 dir="rtl" align="right"><strong>معماری کلی سامانه</strong></h3>

<p dir="rtl" align="right">سامانه را به پنج بخش تقسیم می‌کنیم:</p>

<p align="center"><img src="assets/images/image-01.png" alt="تصویر 9" /></p>

<h3 dir="rtl" align="right"><strong>نکته معماری:</strong></h3>

<p dir="rtl" align="right">سنسورها مستقیماً وارد YOLO نمی‌شوند،YOLO  تصویر را پردازش می‌کند و اطلاعات سنسورها در یک برنامه جداگانه، مثلاً با Python، جمع‌آوری می‌شوند. سپس خروجی این دو بخش در لایه تصمیم‌گیری ترکیب می‌شود.</p>

<h3 dir="rtl" align="right"><strong> </strong><strong>شماره پین‌های</strong><strong> Raspberry Pi 4</strong></h3>

<p dir="rtl" align="right">قبل از سیم‌کشی : تفاوت شماره فیزیکی پین و شماره BCM</p>

<p dir="rtl" align="right">مثلاً:</p>

<p dir="rtl" align="right">پین فیزیکی ۳ = GPIO2 = SDA</p>

<p dir="rtl" align="right">پین فیزیکی ۵ = GPIO3 = SCL</p>

<p dir="rtl" align="right">پین فیزیکی ۷ = GPIO4</p>

<p dir="rtl" align="right">پین فیزیکی ۸ = GPIO14 = UART TX</p>

<p dir="rtl" align="right">پین فیزیکی ۱۰ = GPIO15 = UART RX</p>

<p align="center"><img src="assets/images/image-25.jpg" alt="تصویر 10" /></p>

<p dir="rtl" align="right">این جدول پین‌های مورد استفاده در طرح پیشنهادی را نشان می‌دهد:</p>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">شماره فیزیکی</th><th dir="auto" align="center">نام</th><th dir="auto" align="center">کاربرد در پروژه</th></tr>
<tr><td dir="auto" align="center">1</td><td dir="auto" align="center">3.3V</td><td dir="auto" align="center">تغذیه سنسورها</td></tr>
<tr><td dir="auto" align="center">2</td><td dir="auto" align="center">5V</td><td dir="auto" align="center">خروجی تغذیه ۵ ولت</td></tr>
<tr><td dir="auto" align="center">3</td><td dir="auto" align="center">GPIO2 / SDA</td><td dir="auto" align="center">خط داده I²C</td></tr>
<tr><td dir="auto" align="center">4</td><td dir="auto" align="center">5V</td><td dir="auto" align="center">خروجی تغذیه ۵ ولت</td></tr>
<tr><td dir="auto" align="center">5</td><td dir="auto" align="center">GPIO3 / SCL</td><td dir="auto" align="center">کلاک I²C</td></tr>
<tr><td dir="auto" align="center">6</td><td dir="auto" align="center">GND</td><td dir="auto" align="center">زمین مشترک</td></tr>
<tr><td dir="auto" align="center">7</td><td dir="auto" align="center">GPIO4</td><td dir="auto" align="center">دیتای DHT22</td></tr>
<tr><td dir="auto" align="center">8</td><td dir="auto" align="center">GPIO14 / TXD</td><td dir="auto" align="center">ارسال UART به GPS</td></tr>
<tr><td dir="auto" align="center">9</td><td dir="auto" align="center">GND</td><td dir="auto" align="center">زمین مشترک</td></tr>
<tr><td dir="auto" align="center">10</td><td dir="auto" align="center">GPIO15 / RXD</td><td dir="auto" align="center">دریافت UART از GPS</td></tr>
<tr><td dir="auto" align="center">11</td><td dir="auto" align="center">GPIO17</td><td dir="auto" align="center">فرمان کنترل عملگر</td></tr>
<tr><td dir="auto" align="center">14</td><td dir="auto" align="center">GND</td><td dir="auto" align="center">زمین مشترک</td></tr>
<tr><td dir="auto" align="center">17</td><td dir="auto" align="center">3.3V</td><td dir="auto" align="center">تغذیه سنسور</td></tr>
<tr><td dir="auto" align="center">20</td><td dir="auto" align="center">GND</td><td dir="auto" align="center">زمین مشترک</td></tr>
</table>


<p dir="rtl" align="right">تمام  GPIOهای Raspberry Pi 4 با منطق ۳٫۳ ولت کار می‌کنند و تحمل ورودی مستقیم ۵ ولت ندارند. این نکته در سیم‌کشی بسیار مهم است.</p>

<p dir="rtl" align="right">I2C  مثل یک مسیر ارتباطی مشترک بین رزبری‌پای و چند سنسور است.</p>

<p dir="rtl" align="right">این ارتباط دو سیم اصلی دارد:</p>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">سیم</th><th dir="auto" align="center">وظیفه</th></tr>
<tr><td dir="auto" align="center">SDA</td><td dir="auto" align="center">انتقال اطلاعات</td></tr>
<tr><td dir="auto" align="center">SCL</td><td dir="auto" align="center">تنظیم زمان و هماهنگی ارتباط</td></tr>
</table>


<p dir="rtl" align="right">به زبان ساده:</p>

<p dir="rtl" align="right">SDA  مثل خطی است که پیام‌ها از آن عبور می‌کنند.</p>

<p dir="rtl" align="right">SCL  مثل ضرب‌آهنگی است که مشخص می‌کند اطلاعات چه زمانی ردوبدل شوند.</p>

<h3 dir="rtl" align="right"><strong>در </strong><strong>این </strong><strong>پروژه چطور وصل می‌شوند؟</strong></h3>

<p dir="rtl" align="right">روی Raspberry Pi 4:</p>

<p dir="rtl" align="right">پین فیزیکی ۳ = SDA</p>

<p dir="rtl" align="right">پین فیزیکی ۵ = SCL</p>

<p dir="rtl" align="right">هر دو سنسور ADS1115 و BH1750 (اندازه گیری شدت نور) از همین دو سیم استفاده می‌کنند.</p>

<h3 dir="rtl" align="right"><strong> </strong><strong>سیم‌کشی سنسورها؛ اتصال دقیق به پین‌ها</strong></h3>

<p dir="rtl" align="right">در این طرح، سه گروه اتصال داریم:</p>

<p dir="rtl" align="right">سنسورهای دیجیتال GPIO</p>

<p dir="rtl" align="right">سنسورهای I²C</p>

<p dir="rtl" align="right">سنسور آنالوگ که از طریق ADS1115 خوانده می‌شود.</p>

<h3 dir="rtl" align="right"><strong>الف) اتصال</strong><strong> DHT22 – </strong><strong>دما و رطوبت هوا</strong></h3>

<p align="center"><img src="assets/images/image-18.jpg" alt="تصویر 11" /></p>

<p dir="rtl" align="right">DHT22  چهار پایه دارد. اگر سنسور خام را از سمت شبکه جلویی آن نگاه کنی، معمولاً ترتیب پایه‌ها از چپ به راست چنین است:</p>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">پایه DHT22</th><th dir="auto" align="center">اتصال به Raspberry Pi 4</th></tr>
<tr><td dir="auto" align="center">VCC</td><td dir="auto" align="center">پین ۱، 3.3V</td></tr>
<tr><td dir="auto" align="center">DATA</td><td dir="auto" align="center">پین ۷، GPIO4</td></tr>
<tr><td dir="auto" align="center">NC</td><td dir="auto" align="center">بدون اتصال</td></tr>
<tr><td dir="auto" align="center">GND</td><td dir="auto" align="center">پین ۶، GND</td></tr>
</table>


<h3 dir="rtl" align="right"><strong>مقاومت</strong><strong> Pull-up:</strong></h3>

<p dir="rtl" align="right">یک مقاومت ۴٫۷ تا ۱۰ کیلواهم بین DATA و 3.3V  قرار بده:</p>

<p align="center"><img src="assets/images/image-10.png" alt="تصویر 12" /></p>

<p dir="rtl" align="right">اگر سنسورت ماژول آماده و دارای مقاومت روی برد باشد، ممکن است به مقاومت خارجی نیاز نداشته باشد. برچسب پایه‌های ماژول را ملاک قرار می دهیم.</p>

<h3 dir="rtl" align="right"><strong>ب) اتصال سنسور رطوبت خاک و</strong><strong> ADS1115</strong></h3>

<p dir="rtl" align="right">این قسمت یکی از مهم‌ترین بخش‌های سیم‌کشی است.</p>

<p dir="rtl" align="right">خروجی سنسور رطوبت خاک از نوع Analog است، Raspberry Pi 4 ورودی ADC داخلی ندارد؛ بنابراین نمی‌توان خروجی آنالوگ را مستقیماً به GPIO وصل کرد ، راه ‌حل پیشنهادی استفاده از ADS1115 است.</p>

<p align="center"><img src="assets/images/image-07.jpg" alt="تصویر 13" /></p>

<h3 dir="rtl" align="right"><strong>اتصال</strong><strong> ADS1115 </strong><strong>به</strong><strong> </strong><strong> Raspberry Pi</strong><strong>:</strong></h3>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">پایه ADS1115</th><th dir="auto" align="center">پین Raspberry Pi</th></tr>
<tr><td dir="auto" align="center">VDD</td><td dir="auto" align="center">پین ۱، 3.3V</td></tr>
<tr><td dir="auto" align="center">GND</td><td dir="auto" align="center">پین ۹، GND</td></tr>
<tr><td dir="auto" align="center">SDA</td><td dir="auto" align="center">پین ۳، GPIO2</td></tr>
<tr><td dir="auto" align="center">SCL</td><td dir="auto" align="center">پین ۵، GPIO3</td></tr>
<tr><td dir="auto" align="center">ADDR</td><td dir="auto" align="center">GND</td></tr>
<tr><td dir="auto" align="center">A0</td><td dir="auto" align="center">خروجی آنالوگ سنسور خاک</td></tr>
</table>


<p dir="rtl" align="right">با اتصال ADDR به  GND، آدرس معمول ADS1115 برابر 0x48  خواهد بود.</p>

<h3 dir="rtl" align="right"><strong>در پروژه دقیقاً چه اتفاقی می‌افتد؟</strong></h3>

<p dir="rtl" align="right">فرض کن ADS1115 را به رزبری‌پای وصل کرده‌ایم.</p>

<p dir="rtl" align="right">رزبری‌پای از طریق I2C پیام می‌دهد:</p>

<p dir="rtl" align="right">دستگاه شماره <code>0x48</code> لطفاً مقدار سنسور رطوبت خاک را به من بده</p>

<p dir="rtl" align="right">ADS1115 که آدرسش  <code>0x48</code> است، پیام را دریافت می‌کند و اطلاعات اندازه‌گیری را برمی‌گرداند.</p>

<p dir="rtl" align="right">پس <code>0x48</code> نه شماره پین رزبری‌پای است و نه مقدار رطوبت خاک؛ فقط آدرس شناسایی ADS1115 است.</p>

<h3 dir="rtl" align="right"><strong>یک نکته برای پروژه </strong></h3>

<p dir="rtl" align="right">چون در طرح فعلی فقط یک ADS1115 داریم، اتصال ADDR به GND و استفاده از آدرس <code>0x48</code>  کافی است.</p>

<p dir="rtl" align="right">بعد از اتصال، می‌توانیم روی Raspberry Pi این فرمان را اجرا کنیم:</p>

<p dir="rtl" align="right"><code>sudo i2cdetect -y 1</code></p>

<p dir="rtl" align="right">اگر همه چیز درست متصل شده باشد، معمولاً باید عدد <code>48</code><code> </code> را در جدول آدرس‌ها ببینیم.</p>

<h3 dir="rtl" align="right"><strong>اتصال سنسور خاک به</strong><strong> </strong><strong> ADS1115</strong><strong> </strong></h3>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">پایه سنسور خاک</th><th dir="auto" align="center">اتصال</th></tr>
<tr><td dir="auto" align="center">VCC</td><td dir="auto" align="center">3.3V</td></tr>
<tr><td dir="auto" align="center">GND</td><td dir="auto" align="center">GND  مشترک</td></tr>
<tr><td dir="auto" align="center">AOUT</td><td dir="auto" align="center">A0 در ADS1115</td></tr>
<tr><td dir="auto" align="center">DOUT</td><td dir="auto" align="center">بدون اتصال</td></tr>
</table>



<p align="center"><img src="assets/images/image-02.png" alt="تصویر 14" /></p>

<p dir="rtl" align="right">نکته ایمنی: سنسور خاک را با ۳٫۳ ولت تغذیه می‌کنیم تا خروجی آن از محدوده مجاز ورودی ADS1115 در این مدار بالاتر نرود. ورودی A0 را نیز نباید از محدوده تغذیه ADC تجاوز داد. ADS1115 یک ADC شانزده‌بیتی و چهارکاناله است.</p>

<h3 dir="rtl" align="right"><strong>ج) اتصال</strong><strong> BH1750 – </strong><strong>سنسور شدت نور</strong></h3>

<p dir="rtl" align="right">این سنسور برای ثبت نور محیط و بررسی شرایط روشنایی گیاه کاربرد دارد.</p>

<p align="center"><img src="assets/images/image-22.jpg" alt="تصویر 15" /></p>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">پایه BH1750</th><th dir="auto" align="center">پین Raspberry Pi</th></tr>
<tr><td dir="auto" align="center">VCC</td><td dir="auto" align="center">پین ۱، 3.3V</td></tr>
<tr><td dir="auto" align="center">GND</td><td dir="auto" align="center">پین ۹، GND</td></tr>
<tr><td dir="auto" align="center">SDA</td><td dir="auto" align="center">پین ۳، GPIO2</td></tr>
<tr><td dir="auto" align="center">SCL</td><td dir="auto" align="center">پین ۵، GPIO3</td></tr>
<tr><td dir="auto" align="center">ADDR</td><td dir="auto" align="center">GND یا بدون اتصال، بسته به ماژول</td></tr>
</table>


<p dir="rtl" align="right">در این حالت آدرس رایج سنسور 0x23 است.</p>

<p dir="rtl" align="right"><strong>نکته مهم</strong><strong> </strong> BH1750 و ADS1115 هر دو از یک باس I²C استفاده می‌کنند. این کار کاملاً عادی است؛ فقط باید آدرس آن‌ها متفاوت باشد.</p>

<p dir="rtl" align="right">آدرس‌های مورد انتظار برای بررسی با I²C scanner</p>

<p dir="rtl" align="right">ADS1115  -&gt; 0x48</p>

<p dir="rtl" align="right">BH1750   -&gt; 0x23</p>

<p align="center"><img src="assets/images/image-11.png" alt="تصویر 16" /></p>

<h3 dir="rtl" align="right"><strong>د) اتصال</strong><strong> GPS </strong><strong>مدل</strong><strong> </strong><strong> </strong><strong> NEO-6M</strong></h3>

<p dir="rtl" align="right">GPS  برای ثبت مختصات تقریبی محل مشاهده آفت استفاده می‌شود.</p>

<p align="center"><img src="assets/images/image-04.jpg" alt="تصویر 17" /></p>

<p dir="rtl" align="right">ارتباط GPS با Raspberry Pi از طریق UART انجام می‌شود.</p>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">پایه GPS</th><th dir="auto" align="center">اتصال به Raspberry Pi</th></tr>
<tr><td dir="auto" align="center">VCC</td><td dir="auto" align="center">پین ۱، 3.3V</td></tr>
<tr><td dir="auto" align="center">GND</td><td dir="auto" align="center">پین ۱۴، GND</td></tr>
<tr><td dir="auto" align="center">TX</td><td dir="auto" align="center">پین ۱۰، GPIO15 / RXD</td></tr>
<tr><td dir="auto" align="center">RX</td><td dir="auto" align="center">پین ۸، GPIO14 / TXD</td></tr>
</table>


<p dir="rtl" align="right">اتصال TX و RX باید ضربدری باشد:</p>

<p align="center"><img src="assets/images/image-26.png" alt="تصویر 18" /></p>

<p dir="rtl" align="right">برای خواندن مختصات، در ساده‌ترین حالت فقط TX ماژول GPS به RX رزبری نیاز دارد و اتصال RX ماژول الزامی نیست.</p>

<p dir="rtl" align="right"><strong>نکته ولتاژ</strong><strong>:</strong> این اتصال بر اساس ماژول NEO-6M با سطح منطقی ۳٫۳ ولت است. ماژول‌های آماده GPS ممکن است مدار رگولاتور متفاوتی داشته باشند؛ قبل از تغذیه، مشخصات همان برد را بررسی باید کرد. خود گیرنده NEO-6M محدوده تغذیه ۲٫۷ تا ۳٫۶ ولت دارد.</p>

<p dir="rtl" align="right"><strong>نکته مهم :‌</strong>  دقت موقعیت NEO-6M در حدود ۲٫۵ متر CEP است؛ بنابراین GPS معمولی به‌ تنهایی برای سم‌پاشی بسیار دقیق در سطح هر برگ یا نقطه کوچک کافی نیست. برای دقت بالاتر باید سراغ RTK-GNSS ، کالیبراسیون دوربین و تخمین موقعیت نازل نسبت به گیاه رفت.</p>

<h3 dir="rtl" align="right"><strong>هـ) اتصال دوربین</strong><strong> Raspberry Pi Camera V2</strong></h3>

<p align="center"><img src="assets/images/image-19.jpg" alt="تصویر 19" /></p>

<p dir="rtl" align="right">دوربین V2 از طریق کابل فلت به پورت CSI روی برد وصل می‌شود؛ بنابراین به GPIO شماره‌دار وصل نمی‌شود.</p>

<p dir="rtl" align="right">مراحل:</p>

<p dir="rtl" align="right">Raspberry Pi را خاموش کرد.</p>

<p dir="rtl" align="right">کابل فلت را در کانکتور CSI قرار داد.</p>

<p dir="rtl" align="right">جهت کنتاکت‌های کابل را مطابق علامت کانکتور و دفترچه برد تنظیم نمود.</p>

<p dir="rtl" align="right">قفل کانکتور را باید بسته شود .</p>

<p dir="rtl" align="right">دوربین را روی پایه ثابت نصب کرد.</p>

<p dir="rtl" align="right">دوربین را به سمت برگ‌ها و محل احتمالی آفات تنظیم نمود.</p>

<p dir="rtl" align="right">در نرم‌افزار تاریخی Raspbian Buster می‌توان از ابزارهای دوربین همان دوره مانند raspistill  برای آزمایش تصویر استفاده کرد. دوربین V2 دارای حسگر ۸ مگاپیکسلی IMX219 است.</p>

<h2 dir="rtl" align="right"><strong>۵</strong><strong>. </strong><strong>اتصال بخش سم‌پاشی به</strong><strong> Raspberry Pi</strong></h2>

<p dir="rtl" align="right">برای کنترل یک شیر برقی یا پمپ DC کم‌ولتاژ، از ماژول MOSFET سازگار با ورودی منطقی ۳٫۳ ولت استفاده می‌کنیم.</p>

<p align="center"><img src="assets/images/image-15.jpg" alt="تصویر 20" /></p>

<h3 dir="rtl" align="right"><strong>اتصال سمت کنترل</strong><strong>:</strong></h3>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">بخش</th><th dir="auto" align="center">اتصال</th></tr>
<tr><td dir="auto" align="center">ورودی IN ماژول MOSFET</td><td dir="auto" align="center">پین ۱۱، GPIO17</td></tr>
<tr><td dir="auto" align="center">GND منطقی ماژول</td><td dir="auto" align="center">GND رزبری، مثلاً پین ۹</td></tr>
<tr><td dir="auto" align="center">خروجی MOSFET</td><td dir="auto" align="center">سمت منفی بار DC</td></tr>
<tr><td dir="auto" align="center">مثبت پمپ یا شیر برقی</td><td dir="auto" align="center">مثبت منبع تغذیه خارجی</td></tr>
</table>


<p dir="rtl" align="right">برای یک بار DC القایی، دیود محافظ مناسب را موازی بار قرار داد؛ کاتد به مثبت و آند به سمت منفی بار.</p>

<p align="center"><img src="assets/images/image-08.png" alt="تصویر 21" /></p>

<h3 dir="rtl" align="right"><strong>هشدارهای مهم</strong><strong>:</strong></h3>

<p dir="rtl" align="right">پمپ را مستقیم به GPIO نباید وصل کرد.</p>

<p dir="rtl" align="right">پمپ را از خروجی 3.3ولت  یا 5 ولت  رزبری تغذیه نباید کرد.</p>

<p dir="rtl" align="right">برای پمپ، منبع تغذیه مستقل و متناسب با جریان مصرفی آن در نظر باید گرفت.</p>

<p dir="rtl" align="right">منفی منبع تغذیه و GND رزبری در مدار MOSFET غیرایزوله باید مشترک باشند.</p>

<p dir="rtl" align="right">از فیوز و کلید توقف اضطراری استفاده باید کرد.</p>

<p dir="rtl" align="right">قبل از اتصال، مشخصات واقعی ماژول MOSFET و پمپ را بررسی کنیم.</p>

<p dir="rtl" align="right">این مدار فقط کنترل الکتریکی یک بار DC را نشان می‌دهد؛ منطق تصمیم‌گیری برای پاشش باید جداگانه اعتبارسنجی شود و به‌تنهایی نباید با دیدن یک Bounding Box فرمان پاشش بدهد.</p>

<h2 dir="rtl" align="right"><strong>۶</strong><strong>. </strong><strong>جمع‌بندی کامل سیم‌کشی روی یک جدول</strong></h2>

<p dir="rtl" align="right">این جدول را می‌توان به‌عنوان نقشه اصلی اتصال‌ها نگه داشت:</p>

<p align="center"><img src="assets/images/image-03.png" alt="تصویر 22" /></p>

<p dir="rtl" align="right">پین‌های تغذیه و زمین را می‌توان بین چند سنسور به‌صورت مشترک استفاده کرد؛ به شرط آنکه ظرفیت جریان، سیم‌کشی و کیفیت اتصال مناسب باشد.</p>

<h2 dir="rtl" align="right"><strong>۷</strong><strong>. </strong><strong>نصب سیستم‌عامل و نرم‌افزار </strong></h2>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">بخش</th><th dir="auto" align="center">انتخاب پیشنهادی</th></tr>
<tr><td dir="auto" align="center">سیستم‌عامل Raspberry Pi</td><td dir="auto" align="center">Raspbian Buster</td></tr>
<tr><td dir="auto" align="center">معماری اجرا</td><td dir="auto" align="center">ARM</td></tr>
<tr><td dir="auto" align="center">زبان برنامه‌نویسی</td><td dir="auto" align="center">Python 3</td></tr>
<tr><td dir="auto" align="center">کتابخانه تصویر</td><td dir="auto" align="center">OpenCV</td></tr>
<tr><td dir="auto" align="center">فریم‌ورک تشخیص</td><td dir="auto" align="center">Darknet</td></tr>
<tr><td dir="auto" align="center">مدل</td><td dir="auto" align="center">YOLOv3-Tiny</td></tr>
<tr><td dir="auto" align="center">ارتباط سنسورها</td><td dir="auto" align="center">GPIO، I²C، UART</td></tr>
<tr><td dir="auto" align="center">ارتباط با ADS1115</td><td dir="auto" align="center">کتابخانه Python مربوط به ADS1115</td></tr>
<tr><td dir="auto" align="center">ارتباط با GPS</td><td dir="auto" align="center">خواندن NMEA از UART</td></tr>
<tr><td dir="auto" align="center">ثبت داده</td><td dir="auto" align="center">CSV یا SQLite</td></tr>
</table>


<h3 dir="rtl" align="right"><strong>مراحل آماده‌سازی</strong><strong> Raspberry Pi</strong></h3>

<p dir="rtl" align="right">• نصب Raspbian Buster روی microSD</p>

<p dir="rtl" align="right">• فعال‌کردن I²C، UART و دوربین از ابزار تنظیمات سیستم</p>

<p dir="rtl" align="right">• نصب ابزارهای کامپایل و وابستگی‌های Darknet</p>

<p dir="rtl" align="right">• کامپایل Darknet برای معماری ARM</p>

<p dir="rtl" align="right">• انتقال فایل‌های مدل آموزش‌دیده از کامپیوتر</p>

<p dir="rtl" align="right">• آزمایش مدل با یک تصویر ثابت</p>

<p dir="rtl" align="right">• اتصال دوربین و آزمایش تشخیص زنده</p>

<p dir="rtl" align="right">• راه‌اندازی برنامه جداگانه جمع‌آوری اطلاعات سنسورها</p>

<p dir="rtl" align="right">نکته مهم: فایل اجرایی Darknet که روی کامپیوتر x86 کامپایل شده، نباید مستقیماً به Raspberry Pi منتقل شود. باید سورس برنامه روی Raspberry Pi برای معماری ARM کامپایل شود.</p>

<h2 dir="rtl" align="right"><strong>۸</strong><strong>. </strong><strong>آموزش</strong><strong> YOLOv3-Tiny </strong><strong>روی کامپیوتر</strong></h2>

<p align="center"><img src="assets/images/image-27.jpg" alt="تصویر 23" /></p>

<h3 dir="rtl" align="right"><strong>مرحله اول: تهیه دیتاست</strong></h3>

<p dir="rtl" align="right">برای آموزش تشخیص آفات، به تصاویر گیاه و آفات نیاز داریم.</p>

<p dir="rtl" align="right">در این بازسازی، کلاس‌ها را فرضاً این‌طور انتخاب می‌کنم:</p>

<p dir="rtl" align="right">Aphid</p>

<p dir="rtl" align="right">Whitefly</p>

<p dir="rtl" align="right">Caterpillar</p>

<h3 dir="rtl" align="right"><strong>مرحله دوم: برچسب‌گذاری</strong></h3>

<p dir="rtl" align="right">برای هر آفت باید Bounding Box رسم شود.</p>

<p dir="rtl" align="right">فرمت هر فایل برچسب YOLO :</p>

<p align="center"><img src="assets/images/image-20.png" alt="تصویر 24" /></p>

<p dir="rtl" align="right">مختصات باید نرمال‌شده و در بازه صفر تا یک باشند.</p>

<p dir="rtl" align="right">ابزار مناسب برچسب گذاری :‌  LabelImg یا ابزارهای سازگار با YOLO</p>

<h3 dir="rtl" align="right"><strong>مرحله سوم: تقسیم دیتاست</strong></h3>

<p dir="rtl" align="right">یک تقسیم نمونه:</p>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">بخش</th><th dir="auto" align="center">سهم</th></tr>
<tr><td dir="auto" align="center">Train</td><td dir="auto" align="center">70%</td></tr>
<tr><td dir="auto" align="center">Validation</td><td dir="auto" align="center">15%</td></tr>
<tr><td dir="auto" align="center">Test</td><td dir="auto" align="center">15%</td></tr>
</table>


<p dir="rtl" align="right">باید دقت کرد تصاویر بسیار مشابه از یک گیاه یا یک ویدیو بین Train و Test پخش نشوند؛ وگرنه نتیجه ارزیابی بیش از حد خوش‌بینانه می‌شود.</p>

<h3 dir="rtl" align="right"><strong>مرحله چهارم: تنظیم فایل</strong><strong> YOLOv3-Tiny</strong></h3>

<p dir="rtl" align="right">در فایل پیکربندی مدل:</p>

<p dir="rtl" align="right">ورودی را روی 416×416 قرار می‌دهیم.</p>

<p dir="rtl" align="right">تعداد کلاس‌ها را متناسب با دیتاست تنظیم می‌کنیم.</p>

<p dir="rtl" align="right">مقدار classes در هر دو سر تشخیص اصلاح می‌شود.</p>

<p dir="rtl" align="right">مقدار filters در لایه کانولوشن قبل از هر سر تشخیص اصلاح می‌شود.</p>

<p dir="rtl" align="right">برای YOLOv3-Tiny با سه Anchor در هر سر، رابطه تعداد فیلترها چنین است:</p>

<p align="center"><img src="assets/images/image-12.png" alt="تصویر 25" /></p>

<p dir="rtl" align="right">در Tiny باید این تغییر برای هر دو سر تشخیص اعمال شود.</p>

<h3 dir="rtl" align="right"><strong>مرحله پنجم: آموزش</strong></h3>

<p dir="rtl" align="right">اگر از نسخه‌ای از Darknet مانند AlexeyAB استفاده شود، می‌توان آموزش را با وزن‌های اولیه YOLOv3-Tiny آغاز کرد.</p>

<p dir="rtl" align="right">در طول آموزش باید این موارد بررسی شوند:</p>

<p dir="rtl" align="right">Training Loss</p>

<p dir="rtl" align="right">Validation mAP</p>

<p dir="rtl" align="right">Precision</p>

<p dir="rtl" align="right">Recall</p>

<p dir="rtl" align="right">خطاهای تشخیص آفات کوچک</p>

<p dir="rtl" align="right">تفاوت عملکرد در نورهای مختلف</p>

<p dir="rtl" align="right">مدل نهایی لزوماً آخرین checkpoint نیست. باید بهترین checkpoint را با توجه به عملکرد روی داده Validation انتخاب کنیم.</p>

<h2 dir="rtl" align="right"><strong>۹</strong><strong>. </strong><strong>انتقال مدل به</strong><strong> Raspberry Pi 4</strong></h2>

<p dir="rtl" align="right">بعد از آموزش، فایل‌های موردنیاز را منتقل می‌کنیم:</p>

<p align="center"><img src="assets/images/image-28.png" alt="تصویر 26" /></p>

<p dir="rtl" align="right">در Raspberry Pi برنامه Darknet را با این فایل‌ها اجرا می‌کنیم.</p>

<p dir="rtl" align="right">ابتدا با یک تصویر ثابت تست می‌کنیم؛ بعد دوربین CSI را وارد حلقه پردازش می‌کنیم.</p>

<p align="center"><img src="assets/images/image-23.png" alt="تصویر 27" /></p>

<p dir="rtl" align="right">این فرمان یک نمونه از گردش کار Darknet است؛ نام فایل‌ها و مسیرها باید با ساختار واقعی پروژه تطبیق داده شوند.</p>

<h2 dir="rtl" align="right"><strong>۱۰</strong><strong>. </strong><strong>برنامه جمع‌آوری داده سنسورها و ترکیب با خروجی</strong><strong> YOLO</strong></h2>

<p dir="rtl" align="right">در این پروژه دو مسیر داده داریم:</p>

<p align="center"><img src="assets/images/image-16.png" alt="تصویر 28" /></p>

<p dir="rtl" align="right">برای نمونه، هر رکورد ذخیره‌شده می‌تواند چنین ساختاری داشته باشد:</p>

<p align="center"><img src="assets/images/image-09.png" alt="تصویر 29" /></p>

<p dir="rtl" align="right">از این داده‌ها می‌توان برای پایش وضعیت گیاه، تحلیل تنش آبی و ساخت مدل‌های سری زمانی استفاده کرد.</p>

<p dir="rtl" align="right">اما یک نکته علمی مهم: <strong>تشخیص تنش آبی یا پیش‌بینی عملکرد محصول صرفاً با یک اندازه‌گیری رطوبت خاک ممکن نیست</strong><strong>.</strong> باید داده‌ها در طول زمان جمع شوند، برای نوع خاک و گیاه کالیبره شوند و اطلاعات عملکرد واقعی محصول نیز برای آموزش و ارزیابی مدل پیش‌بینی وجود داشته باشد.</p>

<h2 dir="rtl" align="right"><strong>۱۱</strong><strong>. </strong><strong>مشکلات فنی </strong><strong>پروژه:‌</strong></h2>

<table dir="rtl" align="center">
<tr><th dir="auto" align="center">مشکل</th><th dir="auto" align="center">راه‌حل فنی</th></tr>
<tr><td dir="auto" align="center">آفات بسیار کوچک</td><td dir="auto" align="center">بررسی رزولوشن، فاصله دوربین و اندازه ورودی</td></tr>
<tr><td dir="auto" align="center">تغییر نور محیط</td><td dir="auto" align="center">جمع‌آوری داده در شرایط نوری متنوع و افزایش داده</td></tr>
<tr><td dir="auto" align="center">شباهت آفت و بیماری</td><td dir="auto" align="center">بهبود برچسب‌گذاری و تفکیک کلاس‌ها</td></tr>
<tr><td dir="auto" align="center">کندی Raspberry Pi</td><td dir="auto" align="center">استفاده از Tiny، کاهش اندازه ورودی و بهینه‌سازی GPU</td></tr>
<tr><td dir="auto" align="center">نبود ADC داخلی</td><td dir="auto" align="center">استفاده از ADS1115</td></tr>
<tr><td dir="auto" align="center">نوسان سنسور خاک</td><td dir="auto" align="center">کالیبراسیون در خاک خشک و مرطوب</td></tr>
<tr><td dir="auto" align="center">دقت پایین GPS</td><td dir="auto" align="center">GPS بهتر یا RTK و کالیبراسیون هندسی</td></tr>
<tr><td dir="auto" align="center">خطای تصمیم سم‌پاشی</td><td dir="auto" align="center">استفاده از آستانه اطمینان، تأیید تصمیم و کنترل ایمن</td></tr>
</table>


<h3 dir="rtl" align="right"><strong>م</strong><strong>شکلات فنی پروژه و راه‌حل آن‌ها</strong></h3>

<p dir="rtl" align="right">وقتی که دستگاه را در یک مزرعه گوجه‌فرنگی نصب کرده‌ایم. قرار است آفت‌ها را تشخیص دهد و وضعیت گیاه را بررسی کند. در عمل ممکن است چند مشکل پیش بیاید:</p>

<h2 dir="rtl" align="right"><strong>۱</strong><strong>. </strong><strong>آفت خیلی کوچک است</strong></h2>

<p dir="rtl" align="right">وقتی یک حشره کوچک روی برگ نشسته است. دوربین از فاصله زیاد عکس می‌گیرد و حشره در تصویر خیلی ریز دیده می‌شود. در نتیجه YOLO ممکن است آن را نبیند.</p>

<p dir="rtl" align="right">راه‌حل: دوربین را نزدیک‌تر می‌کنیم، تصویر باکیفیت‌تری می‌گیریم و مدل را با نمونه‌های بیشتری از آفات کوچک آموزش می‌دهیم.</p>

<h2 dir="rtl" align="right"><strong>۲</strong><strong>. </strong><strong>نور محیط تغییر می‌کند</strong></h2>

<p dir="rtl" align="right">صبح هوا روشن است، ظهر نور شدید است و عصر هوا تاریک‌تر می‌شود. ممکن است یک حشره در هر کدام از این شرایط ظاهر متفاوتی در تصویر داشته باشد.</p>

<p dir="rtl" align="right">راه‌حل: هنگام آموزش مدل، عکس‌هایی در نورهای مختلف به آن نشان می‌دهیم تا فقط به یک شرایط نوری عادت نکند.</p>

<h2 dir="rtl" align="right"><strong>۳</strong><strong>. </strong><strong>آفت و بیماری گیاه شبیه هم هستند</strong></h2>

<p dir="rtl" align="right">مثلاً لکه‌ای روی برگ دیده می‌شود. ممکن است ناشی از بیماری باشد یا آسیب حشره. مدل ممکن است این دو را اشتباه بگیرد.</p>

<p dir="rtl" align="right">راه‌حل: تصاویر بیشتری از هر حالت جمع‌آوری می‌کنیم و برچسب‌های درست به آن‌ها می‌دهیم تا مدل تفاوت‌ها را یاد بگیرد.</p>

<h3 dir="rtl" align="right"><strong>۴</strong><strong> </strong><strong> Raspberry Pi 4 </strong><strong>ممکن است کند باشد</strong></h3>

<p dir="rtl" align="right">رزبری‌پای کامپیوتر قدرتمندی نیست. وقتی تصویر را می‌گیرد و YOLO را اجرا می‌کند، ممکن است پردازش آن کمی طول بکشد.</p>

<p dir="rtl" align="right">راه‌حل: از YOLOv3-Tiny استفاده می‌کنیم؛ چون نسخه سبک‌تر YOLOv3 است. همچنین می‌توانیم اندازه تصویر را کمتر کنیم تا پردازش سریع‌تر شود.</p>

<h2 dir="rtl" align="right"><strong>۵</strong><strong>. </strong><strong>رزبری‌پای ورودی آنالوگ ندارد</strong></h2>

<p dir="rtl" align="right">سنسور خاک ولتاژ متغیر تولید می‌کند، اما رزبری‌پای نمی‌تواند آن را مستقیماً به‌صورت عدد بخواند.</p>

<p dir="rtl" align="right">راه‌حل: از ADS1115 استفاده می‌کنیم تا ولتاژ سنسور را به عدد تبدیل کند.</p>

<h2 dir="rtl" align="right"><strong>۶</strong><strong>. </strong><strong>سنسور رطوبت خاک ممکن است عدد اشتباه بدهد</strong></h2>

<p dir="rtl" align="right">مثلاً سنسور داخل خاک خشک عددی می‌دهد که برنامه تصور می‌کند خاک هنوز مرطوب است.</p>

<p dir="rtl" align="right">راه‌حل: یک بار سنسور را در خاک خشک و یک بار در خاک مرطوب آزمایش می‌کنیم تا بفهمیم هر عدد نشان‌دهنده چه وضعیتی است. به این کار کالیبره‌کردن می‌گویند.</p>

<h2 dir="rtl" align="right"><strong>۷</strong><strong>. GPS </strong><strong>ممکن است محل آفت را دقیق نشان ندهد</strong></h2>

<p dir="rtl" align="right">GPS به ما می‌گوید دستگاه تقریباً کجای مزرعه قرار دارد؛ اما لزوماً نمی‌تواند محل دقیق یک حشره روی یک برگ را مشخص کند.</p>

<p dir="rtl" align="right">راه‌حل: از GPS دقیق‌تر یا روش‌های کمکی برای مشخص‌کردن محل گیاه و دوربین استفاده می‌کنیم.</p>

<h2 dir="rtl" align="right"><strong>۸</strong><strong>. </strong><strong>ممکن است دستگاه اشتباهی فرمان سم‌پاشی بدهد</strong></h2>

<p dir="rtl" align="right">فرض کن YOLO یک آفت را اشتباه تشخیص دهد و دستگاه فوراً فرمان سم‌پاشی بدهد. این کار می‌تواند باعث مصرف بی‌مورد سم شود.</p>

<p dir="rtl" align="right">راه‌حل: فقط با یک تشخیص فرمان سم‌پاشی ندهیم. میزان اطمینان مدل را بررسی کنیم و قبل از فعال‌کردن پمپ، شرایط و تصمیم نهایی را کنترل کنیم.</p>


<hr/>

<p dir="rtl" align="right"><strong>نسخه با صفحه‌بندی اصلی:</strong> برای مشاهده سند در قالب ثابت و با تصاویر و جدول‌ها، فایل <a href="source/yolo3-original.pdf">PDF</a> را باز کنید. فایل <a href="source/yolo3-original.docx">Word اصلی</a> نیز برای دریافت و ویرایش در دسترس است.</p>