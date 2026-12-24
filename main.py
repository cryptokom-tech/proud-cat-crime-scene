"""Proud Cat, Obvious Crime Scene — make.fun entry.

Copies the finished illustration (entry.png, bundled in this repo) to
/output/entry.png. The picture itself is a wordless picture-book
illustration: a smug orange tabby sits upright, chest puffed, eyes
half-closed in serene self-satisfaction, right beside the terracotta
flowerpot it knocked over — dark soil spilled in a trail across the
floor, the green plant flopped on its side. No words anywhere; the
joke reads at a glance: proud cat, obvious mess, total innocence.

Run: python3 main.py   (writes /output/entry.png, falls back to ./output/)
"""

import os
import shutil
import struct

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1048576  # the gate: at most 1 MiB
MAX_SIDE = 1024      # the gate: at most 1024x1024


def check_gate(path):
    """Verify the bundled picture passes the house gate before copying."""
    size = os.path.getsize(path)
    assert size <= MAX_BYTES, "entry.png is %d bytes, over the 1 MiB gate" % size
    with open(path, "rb") as f:
        head = f.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    w, h = struct.unpack(">II", head[16:24])
    assert w <= MAX_SIDE and h <= MAX_SIDE, "entry.png is %dx%d" % (w, h)
    return size, w, h


def main():
    size, w, h = check_gate(SRC)
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.png")
            shutil.copyfile(SRC, path)
            print("wrote %s (%d bytes, %dx%d, gate OK)" % (path, size, w, h))
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.png to /output or ./output")


if __name__ == "__main__":
    main()
