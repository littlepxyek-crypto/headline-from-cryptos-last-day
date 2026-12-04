#!/usr/bin/env python3
"""The Headline From Crypto's Last Day - make.fun entry.

The entry is one newspaper headline, written in headline voice.
This program checks it against the competition gate (UTF-8 text
of 1-200 characters, not only white space, a single line) and
writes it, unchanged, to entry.txt inside $MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

LINE = "Bitcoin Declared Dead for the 475th and Final Time"

MAX_CHARS = 200


def find_problem(line):
    """Return a short reason string if the line breaks the gate."""
    if not line.strip():
        return "the line is blank"
    if len(line) > MAX_CHARS:
        return "the line is longer than %d characters" % MAX_CHARS
    if "\n" in line or "\r" in line:
        return "the entry must be a single line"
    return None


def main():
    problem = find_problem(LINE)
    if problem is not None:
        print("invalid entry: " + problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        print("verification failed: entry.txt differs", file=sys.stderr)
        return 1
    print("wrote entry.txt (%d characters)" % len(LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
