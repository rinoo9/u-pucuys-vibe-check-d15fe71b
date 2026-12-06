#!/usr/bin/env python3
"""Vibe Check entry for make.fun.

A tiny deterministic program: it writes one funny, specific line naming
the vibe this very codebase gives off to /output/entry.txt.
No network, no input files, no randomness.
"""

import os

ENTRY = (
    "My whole codebase is a Python script whose only job is writing this "
    "sentence, yet it still ships with a README, an MIT LICENSE, and three "
    "badges to feel like a real project."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
