#!/usr/bin/env python3
"""Entry for make.fun: Late Again: Funniest One-Line Excuse.

Writes our one-line excuse for being late to work to /output/entry.txt.
Standard library only, fully deterministic: the same single line is
produced on every run, with no randomness or I/O beyond the output
file itself.
"""

import os

ENTRY = (
    "My GPS said ten minutes. My GPS also said 'turn left' into a lake "
    "last week. I trusted it anyway — in this industry, we call that "
    "loyalty."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
