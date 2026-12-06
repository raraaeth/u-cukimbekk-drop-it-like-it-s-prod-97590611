#!/usr/bin/env python3
"""Write the approved one-line entry to /output/entry.txt.

Output directory resolution: MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR,
then /output. Writes the text as UTF-8 bytes with no trailing newline.

Per the kit RULES, the entry must be a single line of 1-280 characters
and entry.txt must end exactly at the final character, with no trailing
newline. This script performs no other transformation on the text.
"""

import os
import sys

ENTRY_TEXT = (
    "It's Friday, 4:59 p.m.; the deploy button is right there, "
    "and so is my resignation letter, just in case."
)


def main() -> int:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY_TEXT.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
