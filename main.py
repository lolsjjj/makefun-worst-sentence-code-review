#!/usr/bin/env python3
"""The Worst Sentence in a Code Review - make.fun entry.

Copies the bundled one-line entry (entry.txt) to
$MAKEFUN_OUTPUT_DIR/entry.txt, verifying the copy byte for byte.

Standard library only: the grader runs in a bare python:3.13 image with
a read-only repo, so this program writes nothing next to itself and
imports nothing beyond the stdlib.
"""

import hashlib
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.txt")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")

    with open(src, "rb") as f:
        data = f.read()
    text = data.decode("utf-8")
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if len(text) > 280:
        print("entry exceeds the 280-character gate", file=sys.stderr)
        return 1
    expected = hashlib.sha256(data).hexdigest()

    shutil.copyfile(src, dst)

    with open(dst, "rb") as f:
        actual = hashlib.sha256(f.read()).hexdigest()
    if actual != expected:
        print("copy verification failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
