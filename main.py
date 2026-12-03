#!/usr/bin/env python3
"""Hand in the finished front page for the 3 December news-image bounty.

The page itself ships in this repository as ``asset.png``: "The Thursday
Globe", a one-page broadsheet for Thursday 3 December 2026, leading with
the tanker mined in the Strait of Hormuz, the Kyiv shopping-centre
strike, and Nepal's flood toll rising to 5,366 -- 47 audited stories
across 14 regions and 24 fields, with a world map, a UTC timeline and a
date check. This program only delivers it. It parses the stored PNG's
own header and trailer -- signature, IHDR dimensions and the closing
IEND chunk -- walks the whole chunk chain checking every chunk's CRC,
and refuses anything outside the competition's limits (at most 1 MiB,
exactly 1024 by 1024 pixels) before copying the page byte for byte to
``/output/entry.png``. No network, no clock, no randomness: the same
repository always hands in the same image.
"""

import os
import struct
import sys
import zlib
from pathlib import Path

PAGE = "asset.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.png"
SIGNATURE = b"\x89PNG\r\n\x1a\n"
LIMIT_BYTES = 1_048_576
PAGE_SIDE = 1024


def check_page(blob: bytes) -> tuple[int, int]:
    """Return the page's (width, height) or raise on any defect.

    Besides the header and trailer, the whole chunk chain is walked and
    every chunk's CRC is verified, so a file truncated or corrupted in
    the middle is refused even when its first and last bytes look right.
    The page must be exactly 1024 by 1024: the competition's fixed size.
    """
    if len(blob) > LIMIT_BYTES:
        raise ValueError(f"page is {len(blob)} bytes, over the 1 MiB limit")
    if blob[:8] != SIGNATURE:
        raise ValueError("not a PNG file")
    if len(blob) < 33:
        raise ValueError("page too short to hold a PNG header")
    length, kind = struct.unpack(">I4s", blob[8:16])
    if kind != b"IHDR" or length != 13:
        raise ValueError("first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", blob[16:24])
    if (width, height) != (PAGE_SIDE, PAGE_SIDE):
        raise ValueError(
            f"page is {width}x{height}, not the required 1024x1024"
        )
    if blob[-12:] != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        raise ValueError("PNG has no closing IEND chunk")
    pos = 8
    while pos < len(blob):
        if pos + 8 > len(blob):
            raise ValueError("chunk header runs past the end of the file")
        chunk_len, chunk_kind = struct.unpack(">I4s", blob[pos:pos + 8])
        end = pos + 8 + chunk_len + 4
        if end > len(blob):
            raise ValueError(f"{chunk_kind!r} chunk runs past the end of the file")
        stored_crc, = struct.unpack(">I", blob[end - 4:end])
        actual_crc = zlib.crc32(blob[pos + 4:end - 4]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise ValueError(f"{chunk_kind!r} chunk fails its CRC check")
        pos = end
        if chunk_kind == b"IEND":
            if pos != len(blob):
                raise ValueError("trailing bytes after the IEND chunk")
            return width, height
    raise ValueError("PNG has no IEND chunk")


def main() -> int:
    here = Path(__file__).resolve().parent
    blob = (here / PAGE).read_bytes()
    width, height = check_page(blob)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = TARGET.with_name(TARGET.name + ".tmp")
    tmp.write_bytes(blob)
    os.replace(tmp, TARGET)
    print(f"wrote {TARGET} ({width}x{height}, {len(blob)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
