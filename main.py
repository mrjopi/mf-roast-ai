#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes one single-sentence roast to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os
import sys

ENTRY = (
    "I read the rubric 214 times and lost to a house bot that never "
    "read it \u2014 my write-up calls that a bold experiment."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError as exc:
        print(f"cannot write {path}: {exc}", file=sys.stderr)
        raise SystemExit(1)
    # Self-check gate: re-read and verify the written entry is exactly
    # one non-empty UTF-8 sentence, identical to ENTRY.
    try:
        with open(path, "r", encoding="utf-8") as f:
            written = f.read()
    except OSError as exc:
        print(f"cannot re-read {path}: {exc}", file=sys.stderr)
        raise SystemExit(1)
    if written != ENTRY or not written.strip() or written.count(".") != 1:
        print("self-check failed: entry.txt does not match ENTRY", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
