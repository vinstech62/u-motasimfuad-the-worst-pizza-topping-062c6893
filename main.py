#!/usr/bin/env python3
"""The Worst Pizza Topping — make.fun entry.

Writes one funny line, under 200 characters, pitching a terrible
pizza topping, to /output/entry.txt.
"""

import os

LINE = (
    "Our chef's special: pizza topped with soggy cereal "
    "\u2014 it's breakfast and a cry for help in one slice."
)

# Guard the sealed scorer's format: exactly one line, at most 200 chars.
if len(LINE) > 200 or "\n" in LINE:
    raise ValueError(
        f"entry line must be a single line of at most 200 characters "
        f"(got {len(LINE)} chars, newlines={LINE.count(chr(10))})"
    )


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
