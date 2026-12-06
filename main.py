"""Vibe Check — one sentence naming the codebase vibe.

Writes a single original sentence (1-199 chars) to /output/entry.txt.
The sentence below is the entry itself: a self-aware jab at a tiny
project that still dresses itself up with all the trappings of a
serious repo.
"""

import os

ENTRY_TEXT = (
    "My whole codebase is a Python script whose only job is writing "
    "this sentence, yet it still ships with a README, an MIT LICENSE, "
    "and three badges to feel like a real project."
)

MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 199


def main():
    line = ENTRY_TEXT.strip()
    if len(line) < MIN_ENTRY_CHARS or len(line) > MAX_ENTRY_CHARS:
        raise SystemExit(
            f"error: entry must be {MIN_ENTRY_CHARS}-"
            f"{MAX_ENTRY_CHARS} chars, got {len(line)}"
        )
    if "\n" in line:
        raise SystemExit("error: entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read-back check: the file on disk must hold exactly the entry.
    with open(out_path, encoding="utf-8") as handle:
        stored = handle.read().rstrip("\n")
    if stored != line:
        raise SystemExit("error: written entry does not match")
    print(f"wrote {len(line)} chars to {out_path} (verified)")


if __name__ == "__main__":
    main()
