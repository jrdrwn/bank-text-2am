#!/usr/bin/env python3
"""Write the 2 A.M. bank-account text to the entry output file."""

import os
import sys

LINE = (
    "2:13 a.m.: $63.20 'emergency' LED strip approved. "
    "Your available balance is $41.07, and your dignity is still pending."
)


def validate_line(line: str) -> None:
    """Raise ValueError unless line is a single non-empty line under 180 chars."""
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) >= 180:
        raise ValueError("entry line must be under 180 characters")


def main() -> None:
    validate_line(LINE)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    if "--verify" in sys.argv[1:]:
        print(LINE)
        print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
