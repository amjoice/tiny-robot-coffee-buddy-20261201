#!/usr/bin/env python3
"""Tiny Robot Coffee Buddy - entry program.

Writes the pre-rendered artwork (entry.png, shipped in this repo) to
/output/entry.png. Pure standard library so it runs in the plain
python:3.13-slim grading sandbox. Deterministic: same bytes every run.
"""

import os

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # 1 MiB gate cap


def copy_entry(src, dst):
    """Copy src to dst in chunks, verifying it is a whole PNG under the cap."""
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB cap" % size)
    with open(src, "rb") as fin:
        head = fin.read(len(PNG_SIGNATURE))
        if head != PNG_SIGNATURE:
            raise ValueError("entry.png does not start with a PNG signature")
        with open(dst, "wb") as fout:
            fout.write(head)
            while True:
                block = fin.read(65536)
                if not block:
                    break
                fout.write(block)
    return size


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    size = copy_entry(src, dst)
    print("wrote %s (%d bytes)" % (dst, size))


if __name__ == "__main__":
    main()
