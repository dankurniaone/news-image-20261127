"""THE WORLD TODAY — Friday 27 November 2026 (make.fun news-image-20261127).

Standard-library-only entrypoint. The front page was composed during the
build session and ships in this repository as entry.png; this program
simply places that exact file at the grader's output path.

Run locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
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
    print("wrote", target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
