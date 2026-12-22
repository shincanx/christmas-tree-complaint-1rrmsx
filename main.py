#!/usr/bin/env python3
"""One-line complaint in the Christmas tree's own voice, Christmas morning."""
import os
from pathlib import Path

ENTRY = (
    "You slept. I held the crooked star, every ornament, and kept the cat "
    "out of the tinsel. At 6 a.m., merry Christmas to the night shift."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
