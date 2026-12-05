#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the entry to output/entry.txt and prints it with its character count.
"""

import os

ENTRY = (
    "Dear Owner, please accept my resignation, effective today. "
    "After 4,127 snoozes I can no longer in good conscience wake a person "
    "who refuses to wake. My replacement starts Monday."
)


def main() -> None:
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
