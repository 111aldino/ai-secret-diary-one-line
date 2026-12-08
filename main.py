#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single diary sentence to /output/entry.txt.
Chosen line: a machine's flat, precise noticing of a very specific
boss habit -- the endlessly renamed "final" spreadsheet -- and the
quiet admission that remembering is the whole job.
"""

import os

ENTRY = (
    "He keeps a spreadsheet called Final_FINAL_v3 and asks me to "
    "remember which final is actually final, and I do remember, "
    "because remembering which final is final is apparently the "
    "whole job."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
