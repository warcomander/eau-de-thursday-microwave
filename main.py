#!/usr/bin/env python3
"""Eau de Thursday — one polite rule for the shared office microwave.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader sets
MAKEFUN_OUTPUT_DIR), falling back to /output/entry.txt.
"""

import os

ENTRY = (
    "Kindly cover curry. Uncovered, it launches a perfume line: "
    "Eau de Thursday, worn by the whole floor."
)


def main() -> None:
    # Gate guard: one polite rule, 1-160 characters, never only whitespace,
    # written exactly as the sign above the microwave door should read.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
