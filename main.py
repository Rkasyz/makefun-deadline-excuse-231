"""Entry for make.fun: The Funniest Deadline Excuse.

Writes a single original one-line excuse to /output/entry.txt.
The line must be UTF-8 text, 1 to 120 characters, not only whitespace.
Standard library only; fully deterministic, so repeated runs produce
byte-identical output.
"""

import os

ENTRY = (
    "I finished it yesterday, but my past self forgot to tell present "
    "me, and present me is furious at both of us."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
