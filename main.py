"""news-image-20261129 entry: copy the pre-built newspaper front page
for Sunday 29 November 2026 to /output/entry.png, byte for byte.

Standard library only, no network. Fully deterministic: two runs
produce byte-identical output.
"""

import hashlib
import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        print(f"error: {SOURCE} not found", file=sys.stderr)
        sys.exit(1)
    with open(SOURCE, "rb") as f:
        data = f.read()
    source_hash = hashlib.sha256(data).hexdigest()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT, "wb") as f:
        f.write(data)
    with open(OUTPUT, "rb") as f:
        written_hash = hashlib.sha256(f.read()).hexdigest()
    if written_hash != source_hash:
        print("error: output hash does not match source", file=sys.stderr)
        sys.exit(1)
    print(f"Wrote {OUTPUT} ({len(data)} bytes, sha256 {written_hash})")


if __name__ == "__main__":
    main()
