#!/usr/bin/env python3
"""Entry point for the news-image-20261125 bounty submission.

Runs in a standard-library-only grader environment: it imports nothing
beyond the standard library (``os`` and ``shutil``, plus ``hashlib``
and ``sys`` for verification and error reporting).

1. Locate ``entry.png`` next to this file (the repository root).
2. Check it is a real PNG of the expected size and shape (1024x1024)
   by reading its header, not by trusting the file name alone.
3. Copy it to ``$MAKEFUN_OUTPUT_DIR/entry.png`` (default ``out``),
   creating the output directory when needed.
4. Verify the copy byte for byte with SHA-256, then print the
   destination path and the hash.

The image is rendered at build time by ``gen.py`` (which may use
Pillow). This file never renders or edits pixels; it only moves the
finished file into place, so it works where no imaging library exists.

Usage: python3 main.py  (or set MAKEFUN_OUTPUT_DIR first).
Exit status is 0 on success, non-zero on failure, reason on stderr.
"""

import hashlib
import os
import shutil
import sys

ENTRY_FILENAME = "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def repo_dir():
    """Directory holding this file, which is also the repo root."""
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Grader output directory, from the environment or ``out``."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "out")


def entry_path():
    """Absolute path of the image shipped in this repo."""
    return os.path.join(repo_dir(), ENTRY_FILENAME)


def destination_path():
    """Absolute path the grader expects the image at."""
    return os.path.join(output_dir(), ENTRY_FILENAME)


def sha256_of(path):
    """SHA-256 hex digest of a file, read in 64 KiB chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def read_png_header(path):
    """Return (width, height) from a PNG header, or raise ValueError."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: %s" % path)
    if header[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk first: %s" % path)
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def verify_entry(path):
    """Check the shipped image exists and has the expected shape."""
    if not os.path.isfile(path):
        raise FileNotFoundError("missing entry image: %s" % path)
    size = os.path.getsize(path)
    if size >= MAX_BYTES:
        raise ValueError(
            "entry image is %d bytes, must stay under 1 MiB" % size
        )
    width, height = read_png_header(path)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "entry image is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    return width, height


def copy_verified(source, destination):
    """Copy ``source`` to ``destination`` and verify the copy."""
    target_dir = os.path.dirname(destination)
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
    temp_path = destination + ".tmp"
    try:
        shutil.copyfile(source, temp_path)
        if sha256_of(temp_path) != sha256_of(source):
            raise IOError("copy failed hash check: %s" % destination)
        os.replace(temp_path, destination)
    except BaseException:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise
    return sha256_of(destination)


def main():
    """Run the copy and report the result."""
    source = entry_path()
    destination = destination_path()
    try:
        width, height = verify_entry(source)
        digest = copy_verified(source, destination)
    except (OSError, ValueError, IOError) as error:
        print("main.py: %s" % error, file=sys.stderr)
        return 1
    print("entry: %s (%dx%d)" % (source, width, height))
    print("wrote: %s" % destination)
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
