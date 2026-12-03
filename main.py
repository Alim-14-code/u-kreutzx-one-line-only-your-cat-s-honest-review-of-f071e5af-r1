#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review (107 chars) to /output/entry.txt.
"""
import os

ENTRY = "One star. He moved my sunspot, calls my 3am zoomies a disturbance, and still expects cuddles before coffee."


def main():
    # The gate requires 1-120 chars of UTF-8 text, nothing else.
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
