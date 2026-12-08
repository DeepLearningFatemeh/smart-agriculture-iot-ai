import argparse
import subprocess
from datetime import datetime
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="اجرای آموزش Darknet و ذخیره log")
    parser.add_argument("--darknet", default="third_party/darknet/darknet", help="مسیر فایل اجرایی Darknet")
    parser.add_argument("--data", default="data/obj.data")
    parser.add_argument("--cfg", default="darknet/yolov3-tiny-tomato.cfg")
    parser.add_argument("--weights", required=True, help="وزن partial یا وزن قبلی")
    parser.add_argument("--log-dir", default="training_logs")
    args = parser.parse_args()
    for path in (args.darknet, args.data, args.cfg, args.weights):
        if not Path(path).exists():
            raise SystemExit("مسیر پیدا نشد: {}".format(path))
    log_dir = Path(args.log_dir)
    log_dir.mkdir(parents=True, exist_ok=True)
    log_path = log_dir / ("darknet_{}.log".format(datetime.now().strftime("%Y%m%d_%H%M%S")))
    command = [args.darknet, "detector", "train", args.data, args.cfg, args.weights, "-dont_show", "-map"]
    print("اجرا:", " ".join(command))
    with log_path.open("w", encoding="utf-8") as log:
        process = subprocess.Popen(command, stdout=subprocess.PIPE,
                                   stderr=subprocess.STDOUT, universal_newlines=True,
                                   bufsize=1)
        try:
            for line in process.stdout:
                print(line, end="")
                log.write(line)
                log.flush()
        except KeyboardInterrupt:
            process.terminate()
            print("توقف درخواست شد؛ log در", log_path, "ذخیره شده است.")
        code = process.wait()
    if code != 0:
        raise SystemExit("Darknet با کد {} تمام شد. log: {}".format(code, log_path))
    print("پایان آموزش. log:", log_path)


if __name__ == "__main__":
    main()
