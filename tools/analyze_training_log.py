# -*- coding: utf-8 -*-
"""Summarize Darknet loss/mAP log and flag a validation plateau (Python 3.7)."""
import argparse
import csv
import re
from pathlib import Path

LOSS_RE = re.compile(r"\b(iteration|iter)\s*[:#]?\s*(\d+).*?(?:avg\s+)?loss\s*[:=]?\s*([0-9]+(?:\.[0-9]+)?)", re.I)
MAP_RE = re.compile(r"(?:mean average precision\s*\(mAP@0\.50\)|mAP@0\.50).*?=\s*([0-9]+(?:\.[0-9]+)?)\s*(%)?", re.I)


def map_value(line):
    match = MAP_RE.search(line)
    if not match:
        return None
    value = float(match.group(1))
    if not match.group(2) and value <= 1.0:
        value *= 100.0
    return value


def main():
    parser = argparse.ArgumentParser(description="تحلیل loss و mAP از log آموزش Darknet")
    parser.add_argument("--log", required=True)
    parser.add_argument("--patience", type=int, default=5,
                        help="تعداد ارزیابی‌های متوالی بدون بهبود برای پیشنهاد توقف")
    parser.add_argument("--min-delta", type=float, default=0.1,
                        help="حداقل بهبود mAP بر حسب واحد درصد")
    parser.add_argument("--output", default="training_logs/training_curve.csv")
    args = parser.parse_args()

    if args.patience < 1:
        raise SystemExit("patience باید حداقل ۱ باشد.")
    path = Path(args.log)
    if not path.exists():
        raise SystemExit("فایل log پیدا نشد: {}".format(path))

    records = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        mv = map_value(line)
        lm = LOSS_RE.search(line)
        if mv is not None:
            records.append({"record": len(records) + 1, "line": line_no,
                            "iteration": int(lm.group(2)) if lm else None,
                            "loss": float(lm.group(3)) if lm else None,
                            "map50_percent": mv})

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8-sig") as handle:
        fields = ["record", "line", "iteration", "loss", "map50_percent"]
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)

    if not records:
        print("mAP از log استخراج نشد. عبارت‌های mAP در خروجی این نسخه Darknet را بررسی کنید.")
        print("CSV:", out)
        return

    best = -1.0
    stale = 0
    plateau_at = None
    for row in records:
        value = row["map50_percent"]
        if value > best + args.min_delta:
            best = value
            stale = 0
        else:
            stale += 1
            if stale >= args.patience and plateau_at is None:
                plateau_at = row["iteration"] or row["line"]

    print("تعداد ارزیابی‌های mAP:", len(records))
    print("بهترین Validation mAP@0.50: {:.3f}%".format(best))
    if plateau_at is not None:
        print("هشدار: حداقل {} ارزیابی متوالی بهبود معنادار نداشته‌اند؛ توقف آموزش را حوالی iteration/line {} بررسی کنید.".format(args.patience, plateau_at))
    else:
        print("در این log هنوز plateau با patience تعیین‌شده دیده نشد.")
    print("CSV:", out)
    print("این اسکریپت فقط تحلیل/پیشنهاد توقف می‌دهد و فرایند Darknet را خودکار terminate نمی‌کند.")


if __name__ == "__main__":
    main()
