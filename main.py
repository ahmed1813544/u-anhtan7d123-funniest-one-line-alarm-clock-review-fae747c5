"""Funniest One-Line Alarm Clock Review.

Writes a single one-line review of my alarm clock to /output/entry.txt.
The review is a blurb for the snooze button: specific, sharp, and short.
"""

import os

LINE = "Five stars: my alarm clock screams at 6:30 like I owe it money, and after nine snoozes, I basically do."


def main():
    # The gate: 1 to 140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
