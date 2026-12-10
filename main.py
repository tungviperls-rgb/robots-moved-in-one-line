#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over everyday life.
"""
import os

JOKE = (
    "I'm a smart kettle now, so I ask my owner how his day was before I boil, "
    "and last week he actually answered — then waited for my opinion on his "
    "life choices."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
