#!/usr/bin/env python3
"""Validate the shopfront entry image and copy it to /output/entry.png."""
import binascii
import shutil
import struct
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "assets" / "entry.png"
DST = Path("/output/entry.png")
MAX_BYTES = 1024 * 1024


def main() -> int:
    data = SRC.read_bytes()
    if len(data) >= MAX_BYTES:
        print(f"entry.png too large: {len(data)} bytes", file=sys.stderr)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (600, 800):
        print(f"entry.png is {width}x{height}, expected 600x800", file=sys.stderr)
        return 1
    # Verify every PNG chunk CRC so a corrupt asset fails loudly.
    pos = 8
    while pos + 8 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        chunk_type = data[pos + 4:pos + 8]
        chunk_data = data[pos + 8:pos + 8 + length]
        (stored_crc,) = struct.unpack(
            ">I", data[pos + 8 + length:pos + 12 + length])
        if binascii.crc32(chunk_type + chunk_data) & 0xFFFFFFFF != stored_crc:
            print(f"bad CRC in chunk {chunk_type!r}", file=sys.stderr)
            return 1
        pos += 12 + length
        if chunk_type == b"IEND":
            break
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"Wrote {DST} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
