"""Excuse-Off v2: one deadpan line about a deleted backup snapshot.

Writes exactly one line (1-180 chars) to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

# The excuse is assembled from named beats so each beat can be
# reviewed on its own: the act, the absurd motive, the discovery.
SEGMENTS = [
    "I deleted the backup snapshot to save a few bytes,",
    "then discovered the disaster recovery plan was a sticky note",
    "reading restore from vibes.",
]

MIN_CHARS = 1
MAX_CHARS = 180

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def build_line():
    line = " ".join(SEGMENTS)
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1-180 chars, got %d" % len(line))
    if line.count("\n") != 0 or not line.strip():
        raise ValueError("line must be a single non-blank line")
    return line


def main():
    line = build_line()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
