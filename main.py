# Sofa Fluff Denial — pairwise image judge entry.
# The picture: a golden retriever sitting proudly amid exploded teal sofa
# cushion fluff, one paw raised in solemn denial, fluff on its head and nose,
# the shredded cushion at its feet. The program ships that 1024x1024 PNG
# (entry.png beside this file) to /output/entry.png, byte for byte, and
# verifies the copy round-trips so both grader runs write identical bytes.

import hashlib
import os
import shutil
import struct


def png_size(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    width, height = png_size(source)
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    size = os.path.getsize(source)
    if size > 1024 * 1024:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB cap")

    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    # Write beside the target first, then rename, so a grader that starts
    # reading early never sees a half-copied picture.
    staging = "/output/.entry-staging.png"
    shutil.copyfile(source, staging)
    os.chmod(staging, 0o644)
    os.replace(staging, target)

    def digest(path):
        with open(path, "rb") as fh:
            return hashlib.sha256(fh.read()).hexdigest()

    if digest(source) != digest(target):
        raise ValueError("verification failed: /output/entry.png differs")
    print(f"OK: wrote {target} ({size} bytes, {width}x{height}).")


if __name__ == "__main__":
    main()
