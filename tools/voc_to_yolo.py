import argparse
import csv
import xml.etree.ElementTree as ET
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="تبدیل برچسب Pascal VOC به YOLO با نگاشت کلاس مشخص")
    parser.add_argument("--xml-dir", required=True)
    parser.add_argument("--mapping", required=True, help="CSV با ستون‌های source_name,class_id")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    mapping = {}
    with open(args.mapping, newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            mapping[row["source_name"].strip()] = int(row["class_id"])
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    converted, skipped = 0, 0
    for xml_path in sorted(Path(args.xml_dir).glob("*.xml")):
        root = ET.parse(str(xml_path)).getroot()
        size = root.find("size")
        if size is None:
            print("فاقد size:", xml_path)
            skipped += 1
            continue
        width = float(size.findtext("width", "0"))
        height = float(size.findtext("height", "0"))
        if width <= 0 or height <= 0:
            print("ابعاد نامعتبر:", xml_path)
            skipped += 1
            continue
        rows = []
        for obj in root.findall("object"):
            source_name = (obj.findtext("name") or "").strip()
            if source_name not in mapping:
                continue
            box = obj.find("bndbox")
            if box is None:
                continue
            xmin = float(box.findtext("xmin", "0"))
            ymin = float(box.findtext("ymin", "0"))
            xmax = float(box.findtext("xmax", "0"))
            ymax = float(box.findtext("ymax", "0"))
            xmin = min(max(xmin, 0.0), width)
            xmax = min(max(xmax, 0.0), width)
            ymin = min(max(ymin, 0.0), height)
            ymax = min(max(ymax, 0.0), height)
            if xmax <= xmin or ymax <= ymin:
                continue
            cx = ((xmin + xmax) / 2.0) / width
            cy = ((ymin + ymax) / 2.0) / height
            bw = (xmax - xmin) / width
            bh = (ymax - ymin) / height
            rows.append("{} {:.6f} {:.6f} {:.6f} {:.6f}".format(mapping[source_name], cx, cy, bw, bh))
        (output / (xml_path.stem + ".txt")).write_text("\n".join(rows) + ("\n" if rows else ""), encoding="utf-8")
        converted += 1
    print("XML پردازش‌شده:", converted, "| ناموفق:", skipped)
    print("تصاویر بدون کلاس هدف، فایل txt خالی می‌گیرند و به‌عنوان نمونه منفی می‌توانند باقی بمانند.")


if __name__ == "__main__":
    main()
