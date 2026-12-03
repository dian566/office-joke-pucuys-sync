#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — writes a single office joke to /output/entry.txt."""

import os

MAX_LEN = 200

ENTRY = "He scheduled a 'quick sync' to discuss why our last quick sync needed a follow-up sync."

def main():
    if not 1 <= len(ENTRY) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
