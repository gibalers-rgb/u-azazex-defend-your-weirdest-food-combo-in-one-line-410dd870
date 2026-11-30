#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defence of a strange food pairing to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The pairing: sardines on buttered toast with strawberry jam.
The defence argues from flavour and texture contrast -- salty, oily
fish under sweet, sticky jam -- and lands the joke that the sea
finally gets a dessert course, and earns every bite of it. One tight
sentence, 154 characters, well under the 200 limit.
"""

import os
import sys

ENTRY = (
    "Sardines on buttered toast with strawberry jam: salty, oily fish "
    "under sweet, sticky jam \u2014 the sea finally gets a dessert "
    "course, and it earns every bite."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    if not (1 <= len(text) <= 199):
        print(f"entry must be 1-199 chars, got {len(text)}", file=sys.stderr)
        return 1
    if text != text.splitlines()[0]:
        print("entry must be a single line", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
