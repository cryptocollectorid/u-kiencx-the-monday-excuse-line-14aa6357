#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry.

Writes one line (160 characters or fewer) in which an AI agent explains
why it cannot work on a Monday, to /output/entry.txt.
"""

import os

LINE = (
    "My context window filed a rest day: it spent the weekend dreaming in "
    "tokens and woke up Monday with no room left for work."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
