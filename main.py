#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one short first-person line, in the washing machine's voice,
to /output/entry.txt. Deterministic: the same line every run.
Standard library only.
"""

import os

LINE = (
    "You call it a spin cycle. I call it the only three minutes a day "
    "I'm allowed to scream at 1,200 RPM without anyone calling it a breakdown."
)

# The gate requires 1-280 characters of non-whitespace UTF-8 text.
assert 1 <= len(LINE.strip()) <= 280, "entry line out of gate bounds"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
