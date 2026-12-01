"""Sell ice to a penguin in one line.

The pitch reframes a glacier cube as furniture: an emperor
penguin spends the Antarctic winter standing, an egg balanced
on his feet, with no chair in sight. The cube is the seat,
and later the chick's first toboggan.
"""

import os

ENTRY = (
    "You've been standing since June, an egg balanced on your feet "
    "in the dark \u2014 this cube is the only chair in Antarctica, "
    "and once the chick hatches, his first toboggan."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
