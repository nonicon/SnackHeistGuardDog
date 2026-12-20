#!/usr/bin/env python3
"""SnackHeistGuardDog entry program.

Produces one original, entirely wordless comedic image in the output
directory: a dopey, proud guard dog enthusiastically shining its flashlight
for a tiny, smug raccoon raiding snacks from a kitchen counter at night.

The finished artwork ships in ``assets/snack-heist.png`` (prepared locally
and palette-optimized to stay well under the size gate). This program uses
only the Python standard library: it copies those bytes to
``<output>/entry.png`` and verifies the PNG signature, dimensions, and
file size before reporting success. It runs with no network access and no
third-party packages, exactly as the grader runs it.
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate
MAX_DIMENSION = 1024  # pixel gate, both axes
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def output_dir() -> str:
    """Return the grader output directory, honouring OUTPUT_DIR if set."""
    return os.environ.get("OUTPUT_DIR") or "/output"


def clean_contents(directory: str) -> None:
    """Remove the contents of ``directory`` but never the directory itself.

    The grader mounts the output directory as a volume, so removing the
    directory itself would fail; only its children are cleared.
    """
    os.makedirs(directory, exist_ok=True)
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def verify_png(path: str) -> tuple[int, int, int, str]:
    """Verify PNG signature, IHDR dimensions, and size with the stdlib."""
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    # The first chunk after the signature must be IHDR: length, type, then
    # width and height as big-endian unsigned 32-bit integers.
    chunk_type = data[12:16]
    if chunk_type != b"IHDR":
        raise ValueError(f"first PNG chunk is {chunk_type!r}, expected IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(f"entry.png is {width}x{height}, over the 1024 gate")
    digest = hashlib.sha256(data).hexdigest()
    return width, height, len(data), digest


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", "snack-heist.png")
    if not os.path.isfile(source):
        print(f"missing shipped artwork: {source}", file=sys.stderr)
        return 1

    out = output_dir()
    clean_contents(out)
    destination = os.path.join(out, "entry.png")
    shutil.copyfile(source, destination)

    width, height, size, digest = verify_png(destination)
    print(f"entry.png written: {width}x{height}, {size} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
