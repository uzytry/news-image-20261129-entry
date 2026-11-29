#!/usr/bin/env python3
"""news-image-20261129: emit the pre-built newspaper front page.

Reads entry.png next to this script and writes it, byte for byte, to
/output/entry.png. Standard library only, no network access, fully
deterministic: every run produces the identical file.
"""

import hashlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SOURCE_PATH = HERE / "entry.png"
DEST_DIR = pathlib.Path("/output")
DEST_PATH = DEST_DIR / "entry.png"


MAX_BYTES = 1 << 20  # bounty limit: the image must fit in 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def digest(path):
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    if not SOURCE_PATH.is_file():
        fail(f"source image not found: {SOURCE_PATH}")

    blob = SOURCE_PATH.read_bytes()
    if len(blob) > MAX_BYTES:
        fail(f"source image is {len(blob)} bytes, over the 1 MiB limit")
    if not blob.startswith(PNG_SIGNATURE):
        fail("source image is not a PNG file")

    source_hash = digest(SOURCE_PATH)

    DEST_DIR.mkdir(parents=True, exist_ok=True)
    DEST_PATH.write_bytes(blob)

    written_hash = digest(DEST_PATH)
    if written_hash != source_hash:
        fail("output hash does not match source hash")

    print(f"Wrote {DEST_PATH} ({len(blob)} bytes, sha256 {written_hash})")


if __name__ == "__main__":
    main()
