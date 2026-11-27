#!/usr/bin/env python3
"""THE WORLD TODAY — Friday 27 November 2026, round 2.

Rebuilt broadsheet for the make.fun news-image-20261127 bounty: 39 dated
stories from a single day, a world map with 21 places, a UTC timeline, a
numbers rail and a date check printed on the page. Round 1 carried five
stories and ranked 4712 of 6050; this rebuild starts from zero with 39.
The page was rendered
by tools/build_r2.py from real file photos (Wikimedia Commons, honestly
captioned) and a recoloured public-domain blank world map; it ships in
this repository as entry.png. This program only copies that finished
page to the output directory the grader expects.

Standard library only. Deterministic: the same input bytes always
produce the same output bytes.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
# The competition gate refuses images over 1 MiB, so fail loudly here
# instead of shipping a file the grader would reject.
MAX_BYTES = 1048576


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png is missing from the repository", file=sys.stderr)
        return 1
    if os.path.getsize(SOURCE) > MAX_BYTES:
        print("entry.png is over the 1 MiB gate limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    if sha256_of(SOURCE) != sha256_of(target):
        print("copied file differs from the repository image", file=sys.stderr)
        return 1
    print("wrote", target, os.path.getsize(target), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
