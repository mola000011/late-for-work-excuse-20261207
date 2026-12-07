#!/usr/bin/env python3
"""The Silent Protest — a late-for-work excuse with no traffic in it.

Writes the single-sentence entry to /output/entry.txt. Stdlib only.
"""
import os

LINE = (
    "Sorry I'm late: my house key staged a silent protest inside the "
    "lock, and negotiations required a locksmith, a neighbor, and my "
    "dignity as collateral."
)


def main():
    # Gate: one line, an excuse a person could say at the office door.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
