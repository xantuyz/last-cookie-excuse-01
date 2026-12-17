#!/usr/bin/env python3
"""Write one excuse line for the last Christmas cookie."""

import os
import sys
from pathlib import Path

LINE = (
    "It had been making eye contact with everyone for an hour, "
    "so I ate it to end the standoff."
)


def output_path() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1]) / "entry.txt"
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 120 or "\n" in LINE:
        raise ValueError("line must be one line of 1 to 120 characters")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
