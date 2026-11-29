#!/usr/bin/env python3
"""news-image-20261128 entrypoint (Python 3.13, standard library only).

Writes the pre-rendered front page for Saturday 28 November 2026 to the
output directory as entry.png. The image is drawn ahead of time by
render.py and shipped in this repository; this program only copies it,
checks the copy byte-for-byte, and enforces the 1 MiB size gate.
Runs with no network and no third-party packages.
"""
import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.png"
MAX_BYTES = 1024 * 1024  # the gate allows at most 1 MiB


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(65536)
            if not block:
                break
            h.update(block)
    return h.hexdigest()


def verify_copy(src, dst):
    """True when the destination is a byte-for-byte copy of the source."""
    if os.path.getsize(src) != os.path.getsize(dst):
        return False
    return digest(src) == digest(dst)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(src):
        print(f"missing {SOURCE_NAME} next to main.py", file=sys.stderr)
        return 1
    if os.path.getsize(src) > MAX_BYTES:
        print(f"{SOURCE_NAME} is {os.path.getsize(src)} bytes, over the 1 MiB gate",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, SOURCE_NAME)
    shutil.copyfile(src, dst)
    if not verify_copy(src, dst):
        print("copy verification failed: destination differs from source",
              file=sys.stderr)
        return 1
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes, sha256 {digest(dst)[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
