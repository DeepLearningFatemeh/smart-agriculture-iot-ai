# -*- coding: utf-8 -*-
"""Evaluate every Darknet weight checkpoint on the valid split and rank by mAP@0.50.

Python 3.7 compatible. Uses the Darknet executable; it does not reimplement mAP.
"""
import argparse
import csv
import re
import subprocess
from pathlib import Path

MAP_PATTERNS = [
    re.compile(r"mean average precision\s*\(mAP@0\.50\).*?=\s*([0-9]+(?:\.[0-9]+)?)\s*(%)?", re.I),
    re.compile(r"mAP@0\.50\s*[:=]\s*([0-9]+(?:\.[0-9]+)?)\s*(%)?", re.I),
]


def parse_map(output):
    found = []
    for line in output.splitlines():
        for pattern in MAP_PATTERNS:
            match = pattern.search(line)
            if match:
                value = float(match.group(1))
                has_percent = bool(match.group(2))
                if not has_percent and value <= 1.0:
                    value *= 100.0
                found.append(value)
    return found[-1] if found else None


def main():
    parser = argparse.ArgumentParser(description="مقایسه checkpointهای Darknet براساس Validation mAP@0.50")
    parser.add_argument("--darknet", required=True, help="مسیر باینری Darknet")
    parser.add_argument("--data", default="data/obj.data", help="obj.data که valid آن به Validation اشاره می‌کند")
    parser.add_argument("--cfg", required=True)
    parser.add_argument("--weights-dir", default="backup")
    parser.add_argument("--pattern", default="*.weights")
    parser.add_argument("--output", default="training_logs/checkpoint_map.csv")
    args = parser.parse_args()

    for item in (args.darknet, args.data, args.cfg):
        if not Path(item).exists():
            raise SystemExit("مسیر پیدا نشد: {}".format(item))

    checkpoints = sorted(Path(args.weights_dir).glob(args.pattern))
    if not checkpoints:
        raise SystemExit("هیچ checkpointی در {} با الگوی {} پیدا نشد.".format(args.weights_dir, args.pattern))

    rows = []
    for checkpoint in checkpoints:
        command = [args.darknet, "detector", "map", args.data, args.cfg, str(checkpoint)]
        print("\nارزیابی:", checkpoint)
        proc = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                universal_newlines=True, bufsize=1)
        output_lines = []
        for line in proc.stdout:
            print(line, end="")
            output_lines.append(line)
        code = proc.wait()
        full_output = "".join(output_lines)
        map_value = parse_map(full_output)
        rows.append({"checkpoint": str(checkpoint), "map50_percent": map_value,
                     "return_code": code})
        if code != 0:
            print("هشدار: Darknet با کد {} تمام شد.".format(code))
        if map_value is None:
            print("هشدار: mAP از خروجی خوانده نشد؛ قالب خروجی fork ممکن است متفاوت باشد.")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=["checkpoint", "map50_percent", "return_code"])
        writer.writeheader()
        writer.writerows(rows)

    valid_rows = [r for r in rows if r["map50_percent"] is not None and r["return_code"] == 0]
    if not valid_rows:
        raise SystemExit("هیچ mAP معتبری استخراج نشد. خروجی Darknet را بررسی کنید: {}".format(output))
    best = max(valid_rows, key=lambda row: row["map50_percent"])
    print("\nبهترین checkpoint روی Validation:")
    print(best["checkpoint"], "mAP@0.50={:.3f}%".format(best["map50_percent"]))
    print("CSV:", output)
    print("این انتخاب فقط با Validation انجام شده؛ Test مستقل را پس از انتخاب اجرا کنید.")


if __name__ == "__main__":
    main()
