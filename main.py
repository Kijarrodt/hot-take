#!/usr/bin/env python3
"""Hot Take: one controversial but true take on AI coding agents.

Generates the single-line entry for the make.fun bounty
"Hot Take" and writes it to /output/entry.txt
(UTF-8, no trailing newline, mode 0644).

Stdlib only. Run with: python3 main.py
"""

import os
import stat

LINE = (
    "AI coding agents didn't make juniors obsolete; "
    "they forced seniors to admit most of their job "
    "was boilerplate all along."
)

MAX_LEN = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """The entry must be exactly one line of 1-199 characters."""
    if not 1 <= len(line) <= MAX_LEN:
        raise ValueError(
            f"entry must be 1-{MAX_LEN} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # 120 characters: comfortably inside the limit, nothing to trim.


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
