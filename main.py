#!/usr/bin/env python3
"""Your Fridge's Funniest One-Line Complaint About You.

Writes exactly one line to /output/entry.txt: the fridge complains that
the leftovers its owner keeps hoping will turn into dinner have instead
become a science experiment that pays no rent.

Entry (137 chars, one line, file total 138 bytes incl. trailing newline):
  "You open me every night hoping the leftovers turned into dinner —
   they didn't, they're a science experiment now, and they don't pay rent."
The em dash is a single Unicode character; the sealed gate measures the
whole file (line + newline) against 280, so 138 bytes is safely inside.
"""

import os

ENTRY = (
    "You open me every night hoping the leftovers turned into dinner "
    "\u2014 they didn't, they're a science experiment now, "
    "and they don't pay rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
