#!/usr/bin/env python3
"""news-image-20261129 — copy-program entry point.

Copies the pre-rendered entry.png (rendered with PIL at build time,
1024x1024, well under 1 MiB) into $MAKEFUN_OUTPUT_DIR.

Stdlib only. No rendering happens at grade time, no network, no
environment-driven code execution — the output directory is read as
a plain path string.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not os.path.isfile(SRC):
        print("missing entry image: " + SRC, file=sys.stderr)
        return 1
    size = os.path.getsize(SRC)
    if size == 0:
        print("entry image is empty", file=sys.stderr)
        return 1
    if size > 1024 * 1024:
        print("entry image exceeds 1 MiB", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    copied = os.path.getsize(dst)
    if copied != size:
        print("copy failed: size mismatch", file=sys.stderr)
        return 1
    print("copied entry.png (%d bytes) -> %s" % (copied, dst))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
