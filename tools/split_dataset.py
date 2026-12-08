import argparse
import csv
import random
import shutil
from collections import defaultdict
from pathlib import Path

IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".bmp")


def main():
    parser = argparse.ArgumentParser(description="تقسیم دیتاست YOLO بر اساس گروه برای جلوگیری از نشت داده")
    parser.add_argument("--images", default="data/raw/images")
    parser.add_argument("--labels", default="data/raw/labels")
    parser.add_argument("--groups-csv", default="", help="CSV با ستون‌های filename,group_id")
    parser.add_argument("--output", default="data/splits")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--train", type=float, default=0.70)
    parser.add_argument("--val", type=float, default=0.15)
    parser.add_argument("--test", type=float, default=0.15)
    args = parser.parse_args()
    if abs(args.train + args.val + args.test - 1.0) > 1e-6:
        raise SystemExit("مجموع نسبت‌های train/val/test باید برابر یک باشد.")

    image_dir, label_dir = Path(args.images), Path(args.labels)
    images = sorted([p for p in image_dir.iterdir() if p.suffix.lower() in IMAGE_EXTS])
    group_map = {}
    if args.groups_csv:
        with open(args.groups_csv, newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                group_map[Path(row["filename"]).stem] = row["group_id"]
    else:
        print("هشدار: groups-csv داده نشده؛ هر تصویر یک گروه مستقل فرض می‌شود. برای تصاویر ویدئویی این کار ممکن است نشت داده ایجاد کند.")

    groups = defaultdict(list)
    for image in images:
        label = label_dir / (image.stem + ".txt")
        if not label.exists():
            raise SystemExit("برچسب پیدا نشد: {} (برای تصویر بدون آفت هم فایل txt خالی بسازید)".format(label))
        group_id = group_map.get(image.stem, image.stem)
        groups[group_id].append(image)

    rng = random.Random(args.seed)
    items = list(groups.items())
    rng.shuffle(items)
    # گروه‌های بزرگ‌تر ابتدا تخصیص می‌یابند؛ هر گروه فقط در یک split قرار می‌گیرد.
    items.sort(key=lambda item: len(item[1]), reverse=True)
    total = len(images)
    targets = {"train": total * args.train, "val": total * args.val, "test": total * args.test}
    ratios = {"train": args.train, "val": args.val, "test": args.test}
    sizes = {"train": 0, "val": 0, "test": 0}
    assigned = {"train": [], "val": [], "test": []}
    for group_id, group_images in items:
        # انتخاب split با بیشترین کسری نسبی نسبت به هدف.
        split = max(sizes.keys(), key=lambda key: (targets[key] - sizes[key]) / max(targets[key], 1.0))
        assigned[split].append((group_id, group_images))
        sizes[split] += len(group_images)

    output = Path(args.output)
    for split, split_groups in assigned.items():
        out_images = output / "images" / split
        out_labels = output / "labels" / split
        out_images.mkdir(parents=True, exist_ok=True)
        out_labels.mkdir(parents=True, exist_ok=True)
        for _, group_images in split_groups:
            for image in group_images:
                shutil.copy2(str(image), str(out_images / image.name))
                shutil.copy2(str(label_dir / (image.stem + ".txt")), str(out_labels / (image.stem + ".txt")))
        print("{}: {} تصویر (هدف تقریبی {:.0f})".format(split, sizes[split], targets[split]))
    print("تقسیم بر اساس گروه انجام شد. پس از تقسیم، توزیع کلاس‌ها را جداگانه بررسی کنید.")


if __name__ == "__main__":
    main()
