"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

TEXT = 'I rang at 7:00, you slapped me into the laundry basket, and frankly we both needed the day off.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
