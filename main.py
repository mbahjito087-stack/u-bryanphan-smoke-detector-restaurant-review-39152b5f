#!/usr/bin/env python3
"""Smoke detector's one-line restaurant review of a burnt dinner."""

import os

LINE = (
    "BEEP! One star: he called it 'blackened' chicken, served smoke for "
    "ambience, then waved a tea towel at me like I was the fire. "
    "I'm the dramatic one?"
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
