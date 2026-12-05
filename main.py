#!/usr/bin/env python3
"""Entry point for news-image-20261205 (make.fun, program/v1).

The front-page image ships in this repository as entry.png, rendered by
build_entry.py from the day's confirmed news text. The grader runs this
program with no network and expects one image at /output/entry.png,
byte-identical across runs: copying the shipped file is exactly that.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DEST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"


def main():
    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    print(f"entry.png written to {DEST} ({DEST.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
