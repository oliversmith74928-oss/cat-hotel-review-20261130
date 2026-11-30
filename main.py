#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy.

Writes one funny one-line hotel review, in a cat's voice, reviewing its
human the way a guest reviews a hotel stay. Standard library only.
"""
import os


ENTRY = (
    "One star. The bed is lumpy, the staff wakes me at 5 a.m. to serve "
    "food I never ordered, and the minibar is just my own bowl."
)


def validate_entry(text):
    """Gate check: UTF-8 text, 1 to 159 characters, single line, not blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 159:
        raise ValueError("entry is %d characters, over the 159 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
