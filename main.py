#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight: one 140-character line.

The flooded angles are drool, fluffing, memory foam, sleep
talking and "we need to talk". This pillow skips the complaint
department and goes straight for the relationship maths: every
night its person leaves it for the cold side and calls that a
fresh start -- which means, technically, the betrayal and the
betrayed are the same pillow. The twist is saved for the last
two words, and the closing period gives it the snap.
"""

import os

LINE = (
    "Every night you leave me for my cold side and call it a "
    "fresh start, so technically you are cheating on me with me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
