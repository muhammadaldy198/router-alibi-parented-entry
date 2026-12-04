#!/usr/bin/env python3
"""Write one router excuse line to /output/entry.txt."""

import os
from pathlib import Path

LINE = "You set parental controls for 9 p.m., so I cut your best-man toast at 9:00 sharp. I parented."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
