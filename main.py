#!/usr/bin/env python3
"""Write one funny line: the umbrella's excuse for vanishing in the rain."""

import os

ENTRY = (
    "I didn't vanish, I filed for divorce: three taxis, two broken ribs, "
    "and one 'light drizzle' that was legally a waterfall. "
    "I'm an umbrella, not your portable roof."
)


def validate_entry(text: str) -> str:
    """Validate the one-line excuse: single line, 1-280 chars, no stray whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    cleaned = text.strip()
    if not (1 <= len(cleaned) <= 280):
        raise ValueError(f"entry length must be 1-280 chars, got {len(cleaned)}")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if cleaned != text:
        raise ValueError("entry must not have leading/trailing whitespace")
    return cleaned


def main() -> None:
    entry = validate_entry(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
