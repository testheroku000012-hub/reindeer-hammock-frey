#!/usr/bin/env python3
"""Harness Hammock — entry for the make.fun reindeer bounty.

Writes the finished 1024x1024 picture to /output/entry.png.
The picture: a chubby reindeer fast asleep in a hammock it made
from its own red harness straps, strung between two pines, harness
half buckled, while a fully harnessed colleague taps a hoof beside
the waiting sleigh.
"""
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
TARGET = pathlib.Path("/output/entry.png")
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing {SOURCE}", file=sys.stderr)
        return 1
    data = SOURCE.read_bytes()
    if not data.startswith(PNG_MAGIC):
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({TARGET.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
