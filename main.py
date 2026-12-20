#!/usr/bin/env python3
"""Copy the bundled entry image to /output/entry.png after validation.

The entry is a single wordless 1024x1024 PNG illustration: a chubby
reindeer napping in a hammock made from its own red sleigh-harness
straps, while a fully harnessed colleague waits beside the gift-laden
sleigh. This script uses only the Python standard library.
"""

import shutil
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB


def fail(message: str) -> int:
    print(f"error: {message}", file=sys.stderr)
    return 1


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    destination = Path("/output/entry.png")

    if not source.is_file():
        return fail(f"missing bundled image: {source}")

    data = source.read_bytes()
    if len(data) == 0:
        return fail("bundled image is empty")
    if len(data) > MAX_BYTES:
        return fail(f"bundled image is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_MAGIC):
        return fail("bundled image is not a PNG (bad magic bytes)")

    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)

    written = destination.read_bytes()
    if written != data:
        return fail("copied image does not match the bundled image")

    print(f"wrote {destination} ({len(written)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
