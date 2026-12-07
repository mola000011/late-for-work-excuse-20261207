#!/usr/bin/env python3
"""The Silent Protest — a late-for-work excuse with no traffic in it.

Writes the single-sentence entry to /output/entry.txt. Stdlib only.
"""
import os

LINE = (
    "Sorry I'm late: my house key staged a silent protest in the lock, "
    "and talks cost a locksmith, a neighbor, and my dignity"
)


def main():
    # Gate: one line, 1-120 characters, an excuse for the office door.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
