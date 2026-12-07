#!/usr/bin/env python3
"""news-image-20261207 entry: place the day's front page at /output/entry.png.

The front page itself is the file entry.png shipped beside this script
(a newspaper front page for Monday 7 December 2026, drawn by draw.py).
This program copies it to the output directory the grader provides and
refuses to finish if the copy breaks the competition's limits: at most
1 MiB, at most 1024 by 1024 pixels, a whole PNG file. Standard library
only, no network, no randomness: repeated runs write identical bytes.

How the checks are meant to pass, step by step:
  - the bundled image is read once and kept in memory as `source`;
  - png_size reads the width and height out of the IHDR chunk, so a
    file that is not a PNG at all is rejected before anything is
    written;
  - png_complete walks the chunk list and insists on an IEND trailer
    at the very end, so a truncated file cannot slip through;
  - the byte count and both side lengths are checked against the
    competition caps before the output directory is even created;
  - after the copy, the written file is read back and its sha256 is
    compared with the bundled bytes, so a short write fails loudly
    instead of handing the grader a corrupt image.
Nothing here imports anything beyond the standard library, and nothing
depends on the clock, the network, or the filesystem beyond the two
paths named above, which is why two runs always write the same bytes.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUNDLED = HERE / "entry.png"

BYTE_LIMIT = 1_048_576
SIDE_LIMIT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print(f"entry failed: {message}", file=sys.stderr)
    return 1


def png_size(blob):
    """Return (width, height) from a PNG byte string, or None if not a PNG."""
    if len(blob) < 29 or blob[:8] != PNG_MAGIC:
        return None
    if blob[12:16] != b"IHDR":
        return None
    width, height = struct.unpack_from(">II", blob, 16)
    return width, height


def png_complete(blob):
    """True when the bytes hold whole PNG chunks ending in IEND."""
    pos = 8
    while pos + 12 <= len(blob):
        length = struct.unpack_from(">I", blob, pos)[0]
        kind = blob[pos + 4:pos + 8]
        pos += 12 + length
        if kind == b"IEND":
            return pos == len(blob)
        if length < 0 or pos > len(blob):
            return False
    return False


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        source = BUNDLED.read_bytes()
    except OSError as exc:
        return fail(f"cannot read bundled entry.png: {exc}")

    size = png_size(source)
    if size is None:
        return fail("bundled entry.png is not a PNG file")
    if not png_complete(source):
        return fail("bundled entry.png is truncated: no IEND trailer")
    width, height = size
    if len(source) > BYTE_LIMIT:
        return fail(f"bundled image is {len(source)} bytes, over the 1 MiB cap")
    if width > SIDE_LIMIT or height > SIDE_LIMIT:
        return fail(f"bundled image is {width}x{height}, over the 1024x1024 cap")

    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    try:
        shutil.copyfile(BUNDLED, target)
    except OSError as exc:
        return fail(f"cannot write {target}: {exc}")

    written = target.read_bytes()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(source).hexdigest():
        return fail("written entry.png does not match the bundled image")
    print(f"wrote {target} ({len(written)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
