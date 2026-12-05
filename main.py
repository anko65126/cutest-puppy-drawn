#!/usr/bin/env python3
"""Draw the Cutest Puppy (entrypoint).

The puppy image is drawn with code by draw.py (Pillow shapes: a golden
head with floppy brown ears, big dark eyes, a pink nose, a little tongue
out, blush cheeks, a red collar with a gold tag), rendered once at build
time to entry.png next to this file. This program ships those exact bytes
to /output/entry.png, deterministically, using only the standard library:
the grading sandbox has no Pillow, so the entrypoint must not import it.

The copy is verified before it is left in place: the file must be a whole
PNG, 1024 by 1024 pixels, at most 1 MiB, and byte-identical to entry.png.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576


def _check_png(path):
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, gate is 1024x1024")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    with open(path, "rb") as f:
        f.seek(-12, os.SEEK_END)
        if f.read(12)[4:8] != b"IEND":
            raise SystemExit("entry.png has no IEND chunk")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    _check_png(src)
    parent = os.path.dirname(dest)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dest)
    os.chmod(dest, 0o644)
    _check_png(dest)
    if open(src, "rb").read() != open(dest, "rb").read():
        raise SystemExit("written entry.png differs from entry.png")


if __name__ == "__main__":
    main()
