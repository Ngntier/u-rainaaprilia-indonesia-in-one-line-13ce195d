#!/usr/bin/env python3
"""Indonesia in One Line — entry for make.fun bounty
u-rainaaprilia-indonesia-in-one-line-13ce195d.

Writes a single line promoting Indonesia to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = (
    "Watch sunrise break over Mount Bromo's ash sea, then eat rendang so "
    "slow-cooked it falls apart before your spoon reaches your mouth \u2014 "
    "book the flight, Indonesia is already waiting at the table."
)


def main() -> None:
    # One concrete scene (a Bromo sunrise) plus one concrete taste
    # (slow-cooked rendang) — the line sells the trip, not the brochure.
    line = LINE.strip()
    if not line or len(line) > 280:
        raise ValueError("entry line must be 1-280 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
