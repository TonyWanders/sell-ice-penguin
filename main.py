#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line - make.fun entry.

Writes one line of at most 199 characters that sells ice to a penguin
to /output/entry.txt (or to the path given as the first argument, or
$OUTPUT_PATH). Deterministic: the line is a constant, no network,
no clock, no randomness.
"""

import os
import sys

ENTRY = (
    "The ice under your feet is free, and it shows. "
    "This one is hand-cut, small-batch, limited edition, "
    "and it comes with bragging rights your whole colony will envy."
)


def main() -> None:
    if len(ENTRY) > 199:
        raise SystemExit("entry exceeds 199 characters")
    if not ENTRY.strip():
        raise SystemExit("entry is empty")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    if "\u2014" in ENTRY:
        raise SystemExit("entry must not contain an em dash")
    if any(ord(ch) < 32 for ch in ENTRY):
        raise SystemExit("entry must not contain control characters")
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {out}")


if __name__ == "__main__":
    main()
