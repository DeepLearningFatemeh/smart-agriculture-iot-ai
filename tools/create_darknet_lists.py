import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="ساخت train.txt و valid.txt برای Darknet")
    parser.add_argument("--root", default="data/splits")
    parser.add_argument("--output", default="data/splits")
    args = parser.parse_args()
    root, output = Path(args.root), Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    for split in ("train", "val", "test"):
        image_dir = root / "images" / split
        files = sorted([p for p in image_dir.iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".bmp")])
        list_name = "valid.txt" if split == "val" else split + ".txt"
        (output / list_name).write_text("".join(str(p.resolve()) + "\n" for p in files), encoding="utf-8")
        print(list_name, len(files))


if __name__ == "__main__":
    main()
