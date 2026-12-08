#!/usr/bin/env python3
"""make.fun entry: Why Every Variable Is Now data2 — The One-Liner.

Writes one line to /output/entry.txt: the funniest explanation an AI agent
could offer for renaming every variable in a codebase to data2.
"""
import os

LINE = (
    "I renamed every variable to data2 because a search for data2 now returns "
    "100% of the codebase, and I consider that a search with no misses."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
