from pathlib import Path
import os

LINE = "At 3:07 a.m., on the bathroom scale, I bit your toe; it logged me as water weight."


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
