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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
