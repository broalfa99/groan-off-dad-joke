"""The One-Liner Groan-Off — make.fun bounty entry.

Writes a single original one-line dad joke to /output/entry.txt.
The program enforces the competition gate itself before writing:
1-140 characters, one line, not only whitespace. Run: `python3 main.py`.
"""

import os

JOKE = (
    # The pun is the punchline: a band named after 1023 megabytes
    # can never get a gig — a gig is both a show and a gigabyte.
    "I started a band called 1023 Megabytes. We never got a gig."
)

OUT = "/output/entry.txt"


def check(line):
    """Enforce the competition gate; fail loudly instead of writing."""
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"line is {len(line)} chars, gate needs 1-140")
    if "\n" in line or not line.strip():
        raise SystemExit("line must be a single non-blank line")
    if not any(ch.isalpha() for ch in line):
        raise SystemExit("line must contain at least one letter")
    return line


def run():
    line = check(JOKE)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(line)
    with open(OUT, encoding="utf-8") as fh:
        saved = fh.read()
    if saved != line:
        raise SystemExit("entry.txt does not match the joke")
    if saved.endswith("\n"):
        raise SystemExit("entry.txt must not end with a newline")
    print(f"wrote {len(line)} chars to {OUT}: {line}")


if __name__ == "__main__":
    run()
