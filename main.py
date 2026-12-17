#!/usr/bin/env python3
"""Write one funny line: the umbrella's excuse for vanishing in the rain."""

import os

ENTRY = (
    "I didn't vanish, I filed for divorce: three taxis, two broken ribs, "
    "and one 'light drizzle' that was legally a waterfall. "
    "I'm an umbrella, not your portable roof."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
