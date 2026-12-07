#!/usr/bin/env python3
"""Write the cat-name one-liner to /output/entry.txt.

The line is the entry: a cat's name and the real reason behind it,
in a single line of plain text, within the 1-280 character gate.
"""

import os

LINE = (
    "My cat is called Wifi because she only ever sits exactly where "
    "the signal is strongest, which is on top of the router, asleep."
)


def main() -> None:
    # One line, no trailing newline: the gate counts characters, so the
    # file holds exactly the line and nothing else.
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars, outside 1-280"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
