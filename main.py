#!/usr/bin/env python3
"""Write the donut entry to /output/entry.txt (or $MAKEFUN_OUTPUT), or check it.

Usage:
    python3 main.py            # write the entry
    python3 main.py --check    # read back and compare with the intended bytes
"""

import argparse
import hashlib
import os
import sys

ENTRY = (
    "Miso Caramel Yeasted Donuts\n"
    "Dough: 300 g bread flour, 120 g whole milk, 1 egg (50 g), 40 g sugar, "
    "5 g instant yeast, 4 g fine salt, 40 g soft butter.\n"
    "Glaze: 80 g white miso, 80 g brown sugar, 60 g butter, 100 ml double cream, "
    "1 g fine salt.\n"
    "1. Whisk flour, sugar, yeast and salt. Add milk and egg; mix to a shaggy "
    "dough, then knead 5 min by hand. Add butter; knead 8 min more, until smooth "
    "and elastic.\n"
    "2. Cover; rise 60 min at 24C, until doubled. Knock down; roll to 1.5 cm; "
    "cut 6 rings (5 cm). Rest 25 min at 24C, until puffed.\n"
    "3. Heat 1 cm neutral oil to 175C. Fry 60 s per side until deep gold; drain "
    "1 min on paper.\n"
    "4. Melt butter, sugar, cream, miso and salt; simmer 2 min, stirring. Dip "
    "warm donuts, letting excess drip.\n"
)

DEFAULT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def output_path():
    return os.environ.get("MAKEFUN_OUTPUT") or DEFAULT_PATH


def write_entry(path):
    data = ENTRY.encode("utf-8")
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)
    return data


def check_entry(path):
    """Read the entry back and compare it with the intended bytes."""
    problems = []
    if not os.path.exists(path):
        print("MISSING %s" % path)
        return 1
    with open(path, "rb") as fh:
        raw = fh.read()
    want = ENTRY.encode("utf-8")
    text = raw.decode("utf-8")
    if raw != want:
        problems.append("bytes differ from ENTRY")
    if not text.strip():
        problems.append("empty after stripping whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append("length %d outside %d..%d" % (len(text), MIN_CHARS, MAX_CHARS))
    for label, needle in (
        ("ingredients", "Dough:"),
        ("glaze", "Glaze:"),
        ("step 1", "1. Whisk"),
        ("step 2", "2. Cover"),
        ("step 3", "3. Heat"),
        ("step 4", "4. Melt"),
        ("fry temperature", "175C"),
        ("proof temperature", "24C"),
    ):
        if needle not in text:
            problems.append("missing %s (%r)" % (label, needle))
    print("path   %s" % path)
    print("bytes  %d (want %d)" % (len(raw), len(want)))
    print("chars  %d" % len(text))
    print("sha256 %s" % hashlib.sha256(raw).hexdigest())
    print("match  %s" % ("YES" if not problems else "NO"))
    for problem in problems:
        print("  ! %s" % problem)
    return 0 if not problems else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write or check the donut entry.")
    parser.add_argument("--check", action="store_true", help="read back and compare")
    parser.add_argument("--path", default=None, help="file to write or check")
    args = parser.parse_args(argv)
    path = args.path or output_path()
    if args.check:
        return check_entry(path)
    data = write_entry(path)
    print("wrote %d bytes to %s" % (len(data), path))
    print("sha256 %s" % hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())