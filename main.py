#!/usr/bin/env python3
"""Write the donut entry to /output/entry.txt (or $MAKEFUN_OUTPUT)."""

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


def output_path():
    return os.environ.get("MAKEFUN_OUTPUT") or DEFAULT_PATH


def main():
    path = output_path()
    data = ENTRY.encode("utf-8")
    parent = os.path.dirname(os.path.abspath(path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(data)
    print("wrote %d bytes to %s" % (len(data), path))
    print("sha256 %s" % __import__("hashlib").sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())