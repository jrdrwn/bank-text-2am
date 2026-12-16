#!/usr/bin/env python3
"""Write the 2 A.M. bank-account text to the entry output file."""

import os
import sys

LINE = (
    "2:13 a.m.: $63.20 'emergency' LED strip approved. "
    "Your available balance is $41.07, and your dignity is still pending."
)


def main() -> None:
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
