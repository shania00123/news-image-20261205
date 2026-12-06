#!/usr/bin/env python3
"""Copy the committed front-page poster to the grader output path.

The poster is rendered offline; at grade time this program only
validates the PNG container and duplicates its bytes unchanged.
"""
import os
import sys
from pathlib import Path

PNG_MAGIC = bytes((137, 80, 78, 71, 13, 10, 26, 10))
BYTE_CAP = 1024 * 1024
EDGE_CAP = 1024


def read_dimensions(blob):
    if len(blob) < 24 or blob[:8] != PNG_MAGIC:
        raise SystemExit("poster.png: bad PNG signature")
    if blob[12:16] != b"IHDR":
        raise SystemExit("poster.png: missing IHDR chunk")
    wide = int.from_bytes(blob[16:20], "big")
    tall = int.from_bytes(blob[20:24], "big")
    return wide, tall


def run():
    folder = Path(__file__).resolve().parent
    poster = folder / "poster.png"
    payload = poster.read_bytes()
    if len(payload) > BYTE_CAP:
        raise SystemExit("poster.png: over the 1 MiB cap")
    wide, tall = read_dimensions(payload)
    if wide > EDGE_CAP or tall > EDGE_CAP:
        raise SystemExit("poster.png: over the 1024px cap")
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.png").write_bytes(payload)
    return 0


if __name__ == "__main__":
    sys.exit(run())
