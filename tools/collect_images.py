import argparse
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import cv2
from app.camera import Camera


def main():
    parser = argparse.ArgumentParser(description="جمع‌آوری تصاویر خام برای ساخت دیتاست")
    parser.add_argument("--config", default="configs/config.json")
    parser.add_argument("--output", default="data/raw/images")
    parser.add_argument("--interval", type=float, default=3.0)
    parser.add_argument("--count", type=int, default=0, help="صفر یعنی تا Ctrl+C ادامه بده")
    args = parser.parse_args()
    import json
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    camera = Camera(cfg["camera"])
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    count = 0
    try:
        while args.count <= 0 or count < args.count:
            frame = camera.read()
            filename = output / "tomato_{:06d}.jpg".format(count + 1)
            if not cv2.imwrite(str(filename), frame):
                raise RuntimeError("ذخیره تصویر ناموفق بود: {}".format(filename))
            print("ذخیره شد:", filename)
            count += 1
            time.sleep(max(0.0, args.interval))
    except KeyboardInterrupt:
        print("جمع‌آوری تصاویر متوقف شد.")
    finally:
        camera.close()


if __name__ == "__main__":
    main()
