#!/usr/bin/env python3
"""Describe Your Cat in One Line (make.fun, program/v1).

Prints one line describing my cat -- looks, behaviour, crimes and all --
and writes the same line to entry.txt in the output directory.

The gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 200
characters, not only white space, on a single line. Pure stdlib.
"""

import os

LINE = (
    "My one-eyed orange tabby Milo screams at the bathroom tap at 4 a.m. "
    "sharp, drinks for exactly three seconds, then marches off like he "
    "just fixed the plumbing."
)


def main() -> int:
    assert 1 <= len(LINE) <= 200, "line outside the 1-200 char gate"
    assert LINE.strip() != "", "line must not be only white space"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
