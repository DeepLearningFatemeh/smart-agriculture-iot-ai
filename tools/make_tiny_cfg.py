import argparse
import re
from pathlib import Path


def set_key(section_lines, key, value):
    pattern = re.compile(r"^\s*" + re.escape(key) + r"\s*=")
    for i, line in enumerate(section_lines):
        if pattern.match(line):
            comment = ""
            if "#" in line:
                comment = "  " + line[line.index("#"):].rstrip()
            section_lines[i] = "{}={}{}\n".format(key, value, comment)
            return
    section_lines.append("{}={}\n".format(key, value))


def main():
    parser = argparse.ArgumentParser(description="ساخت cfg سه‌کلاسه از cfg اصلی YOLOv3-Tiny")
    parser.add_argument("--input", required=True, help="فایل cfg اصلی Darknet")
    parser.add_argument("--output", default="darknet/yolov3-tiny-tomato.cfg")
    parser.add_argument("--classes", type=int, default=3)
    parser.add_argument("--width", type=int, default=416)
    parser.add_argument("--height", type=int, default=416)
    parser.add_argument("--max-batches", type=int, default=6000)
    parser.add_argument("--steps", default="4800,5400")
    parser.add_argument("--hue", type=float, default=0.1)
    parser.add_argument("--angle", type=float, default=0.0)
    parser.add_argument("--saturation", type=float, default=1.5)
    parser.add_argument("--exposure", type=float, default=1.5)
    parser.add_argument("--jitter", type=float, default=0.2)
    parser.add_argument("--random-resize", type=int, default=1)
    args = parser.parse_args()
    if args.classes <= 0:
        raise SystemExit("تعداد کلاس باید مثبت باشد.")
    lines = Path(args.input).read_text(encoding="utf-8").splitlines(True)
    sections = []
    current = None
    for idx, line in enumerate(lines):
        match = re.match(r"^\s*\[([^\]]+)\]", line)
        if match:
            if current is not None:
                current["end"] = idx
                sections.append(current)
            current = {"type": match.group(1).strip().lower(), "start": idx, "end": len(lines)}
    if current is not None:
        current["end"] = len(lines)
        sections.append(current)

    net_sections = [s for s in sections if s["type"] == "net"]
    if not net_sections:
        raise SystemExit("بخش [net] در cfg پیدا نشد.")
    net = net_sections[0]
    net_lines = lines[net["start"] + 1:net["end"]]
    set_key(net_lines, "width", args.width)
    set_key(net_lines, "height", args.height)
    set_key(net_lines, "max_batches", args.max_batches)
    set_key(net_lines, "steps", args.steps)
    set_key(net_lines, "hue", args.hue)
    set_key(net_lines, "angle", args.angle)
    set_key(net_lines, "saturation", args.saturation)
    set_key(net_lines, "exposure", args.exposure)
    set_key(net_lines, "random", args.random_resize)
    lines[net["start"] + 1:net["end"]] = net_lines

    # بعد از ویرایش net، مرزها دوباره محاسبه می‌شوند.
    sections = []
    current = None
    for idx, line in enumerate(lines):
        match = re.match(r"^\s*\[([^\]]+)\]", line)
        if match:
            if current is not None:
                current["end"] = idx
                sections.append(current)
            current = {"type": match.group(1).strip().lower(), "start": idx, "end": len(lines)}
    if current is not None:
        current["end"] = len(lines)
        sections.append(current)

    yolo_sections = [s for s in sections if s["type"] == "yolo"]
    if not yolo_sections:
        raise SystemExit("هیچ بخش [yolo] پیدا نشد؛ مطمئن شوید cfg مربوط به YOLOv3-Tiny است.")
    filters = 3 * (args.classes + 5)
    for yolo in yolo_sections:
        yolo_lines = lines[yolo["start"] + 1:yolo["end"]]
        set_key(yolo_lines, "classes", args.classes)
        set_key(yolo_lines, "jitter", args.jitter)
        lines[yolo["start"] + 1:yolo["end"]] = yolo_lines
        previous_convs = [s for s in sections if s["type"] == "convolutional" and s["start"] < yolo["start"]]
        if not previous_convs:
            raise SystemExit("لایه convolutional پیش از [yolo] پیدا نشد.")
        conv = previous_convs[-1]
        conv_lines = lines[conv["start"] + 1:conv["end"]]
        set_key(conv_lines, "filters", filters)
        lines[conv["start"] + 1:conv["end"]] = conv_lines

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("".join(lines), encoding="utf-8")
    print("ساخته شد:", output)
    print("تعداد headها:", len(yolo_sections), "| classes:", args.classes, "| filters پیش از هر head:", filters)
    if len(yolo_sections) != 2:
        print("هشدار: YOLOv3-Tiny استاندارد معمولاً دو بخش [yolo] دارد؛ تعداد headها را دستی بررسی کنید.")


if __name__ == "__main__":
    main()
