#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes exactly one line to /output/entry.txt: a Yelp-style review in
first person from a single pack of instant noodles rating the person
who keeps boiling it at 2am.
"""

import os

LINE = (
    "★★☆☆☆ Wouldn't be eaten here again: 2:07 a.m., third packet "
    "this week, Tuesday's unwashed mug, essay due at nine still "
    "'Untitled' — somehow I'm the only thing they've finished all week."
)


def validate(line: str) -> None:
    """Fail loudly unless the line passes the competition gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 199
    characters, not only white space, on one line.
    """
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if len(line) > 199:
        raise ValueError(f"entry is {len(line)} characters, over the 199 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
