import argparse
from collections import Counter
from pathlib import Path

IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".bmp")


def main():
    parser = argparse.ArgumentParser(description="بررسی ساختار و برچسب‌های دیتاست YOLO")
    parser.add_argument("--images", default="data/raw/images")
    parser.add_argument("--labels", default="data/raw/labels")
    parser.add_argument("--classes", default="classes/obj.names")
    args = parser.parse_args()
    names = [x.strip() for x in Path(args.classes).read_text(encoding="utf-8").splitlines() if x.strip()]
    image_dir, label_dir = Path(args.images), Path(args.labels)
    images = [p for p in image_dir.iterdir() if p.suffix.lower() in IMAGE_EXTS]
    counts = Counter()
    errors = []
    empty = 0
    for image in images:
        label = label_dir / (image.stem + ".txt")
        if not label.exists():
            errors.append("فایل برچسب وجود ندارد: {}".format(label))
            continue
        lines = [line.strip() for line in label.read_text(encoding="utf-8").splitlines() if line.strip()]
        if not lines:
            empty += 1
        for line_no, line in enumerate(lines, 1):
            parts = line.split()
            if len(parts) != 5:
                errors.append("{}:{} تعداد ستون باید ۵ باشد".format(label, line_no))
                continue
            try:
                class_id = int(parts[0])
                values = [float(v) for v in parts[1:]]
                if class_id < 0 or class_id >= len(names):
                    raise ValueError("شناسه کلاس خارج از محدوده است")
                if any(v < 0.0 or v > 1.0 for v in values):
                    raise ValueError("مختصات باید نرمال‌شده و بین صفر و یک باشند")
                if values[2] <= 0.0 or values[3] <= 0.0:
                    raise ValueError("عرض و ارتفاع باید بزرگتر از صفر باشند")
                cx, cy, bw, bh = values
                if cx - bw / 2.0 < 0 or cy - bh / 2.0 < 0 or cx + bw / 2.0 > 1 or cy + bh / 2.0 > 1:
                    raise ValueError("کادر Bounding Box از محدوده تصویر بیرون زده است")
                counts[class_id] += 1
            except Exception as exc:
                errors.append("{}:{} {}".format(label, line_no, exc))
    print("تعداد تصاویر:", len(images))
    print("تصاویر بدون آفت (label خالی):", empty)
    print("تعداد جعبه‌ها به تفکیک کلاس:")
    for idx, name in enumerate(names):
        print("  {} ({}): {}".format(idx, name, counts[idx]))
    print("تعداد خطا:", len(errors))
    for error in errors[:100]:
        print("ERROR:", error)
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
