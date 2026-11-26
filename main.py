#!/usr/bin/env python3
"""Meme Sprint 3 entry: place the shipped meme where the gate expects it.

The meme itself lives in this repo as meme.jpg (1024x1024, under 1 MiB).
This program only copies it to /output/entry.png, after checking the
gate limits itself (whole JPEG, at most 1024x1024, at most 1 MiB), so a
bad file fails loudly here instead of silently at grading.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "meme.jpg")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def jpeg_dimensions(path):
    """Return (width, height) by parsing the JPEG SOF marker, stdlib only."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG file")
    i = 2
    while i < len(data) - 1:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[i + 5:i + 7], "big")
            width = int.from_bytes(data[i + 7:i + 9], "big")
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = int.from_bytes(data[i + 2:i + 4], "big")
        i += 2 + length
    raise ValueError("no SOF marker found")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.exists(SOURCE):
        print("meme.jpg missing from repo", file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"meme.jpg is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    try:
        width, height = jpeg_dimensions(SOURCE)
    except ValueError as exc:
        print(f"meme.jpg failed validation: {exc}", file=sys.stderr)
        return 1
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"meme.jpg is {width}x{height}, over the 1024x1024 gate",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"wrote {dest} ({width}x{height}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
