#!/usr/bin/env python3
"""A taped sign for the shared office microwave, printed on demand.

The grader points MAKEFUN_OUTPUT_DIR at its output folder; when that
variable is absent the sign lands in /output/entry.txt instead.
"""

import os

SIGN = (
    "Kindly cover curry. Uncovered, it launches a perfume line: "
    "Eau de Thursday, worn by the whole floor."
)


def write_sign() -> str:
    # One polite rule only: short enough for the door, never blank,
    # and warm enough that the whole floor can live with it.
    if not 1 <= len(SIGN) <= 160:
        raise ValueError(len(SIGN))
    if SIGN != SIGN.strip():
        raise ValueError("sign has stray edge whitespace")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SIGN)
    return target


if __name__ == "__main__":
    write_sign()
