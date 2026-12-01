#!/usr/bin/env python3
"""Placard from 3026: write one deadpan museum wall card to /output/entry.txt.

Deterministic, stdlib-only. The entry is a single sentence (205 characters)
explaining an ordinary 2026 household object to future archaeologists.
"""

import os

SENTENCE = (
    "Water gallon, 2026: a nineteen-litre plastic bottle, lifted upside down "
    "onto a dispenser in a ritual requiring two adults and one held breath, "
    "that supplied a household's drinking water for roughly a week."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
