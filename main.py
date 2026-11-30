#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes a single-line deadline excuse to /output/entry.txt.
Python 3, standard library only. Deterministic: every run writes
identical bytes.
"""

import os
import sys

ENTRY = "I finished it yesterday, but my past self forgot to tell present me, and present me is furious at both of us."

MAX_CHARS = 120


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}",
              file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("entry must not start or end with whitespace", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    # Read back and confirm exactly what the grader will see.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
