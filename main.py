#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — entry program.

Writes exactly one sentence to entry.txt inside the output directory.
Deterministic: the same bytes on every run, no trailing newline, no
timestamps, no randomness.

Gate (RULES.txt): entry.txt must be UTF-8 text of 1-200 characters,
not only whitespace.

Usage:
    python3 main.py [output_dir]     # default: /output (sandbox)
"""

import os
import sys

ENTRY = "You check your phone a hundred times a day to confirm someone still needs you."


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
