#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun bounty entry.

Writes one line (140 characters at most) naming the pettiest thing a piece
of software has ever done to a person, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

# The line. Chosen from 8 candidates (see README): a password form that
# rejects the new password for resembling the one it forced you to change —
# the program contradicting itself, in one breath, at your expense.
LINE = (
    "The password form rejected my new password for being too similar "
    "to the password it forced me to change."
)


def main() -> int:
    """Validate the line against the gate, then write it out."""
    text = LINE.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 140:
        print(f"error: entry is {len(text)} chars, over the 140 limit",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
