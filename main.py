#!/usr/bin/env python3
"""Write the competition artifact: one excuse, 140 characters or fewer.

Deterministic by construction: the line is a module constant and the file is
written with explicit UTF-8 encoding and no trailing newline, so every run
produces identical bytes.
"""

import os
import sys

GATE_MAX_CHARS = 140

EXCUSE = "One row. I deleted ONE row. Whoever put ON DELETE CASCADE on users owes me an apology."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    text = EXCUSE
    if not text.strip() or len(text) > GATE_MAX_CHARS:
        print("entry text fails the gate", file=sys.stderr)
        return 1

    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)

    print("wrote {} ({} chars)".format(path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
