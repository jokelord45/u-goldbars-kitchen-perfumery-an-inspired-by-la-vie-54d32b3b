#!/usr/bin/env python3
"""Write one short inspired-by DIY perfume recipe to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """Sweet Iris — DIY perfume inspired by La Vie Est Belle's public notes (original)
Makes 100g with a 1g kitchen scale and clean, dry 150ml bottle; notes are fragrance oils.
Top: blackcurrant 2g, pear 2g.
Heart: iris 2g, jasmine 3g, orange blossom 2g.
Base: praline 3g, vanilla 3g, patchouli 1g, tonka bean 2g.
Perfumer's alcohol 80g (total 100g); juicy fruit, powdery florals, sweet praline-vanilla drydown.
1. Weigh base, then heart, then top oils into bottle, taring after each; swirl 30 seconds.
2. Add alcohol away from flames; cap, shake 1 minute until clear.
3. Macerate 14 days, dark and cool; shake 10 seconds daily for 7 days, then leave alone.
4. Rest 2 days, pour into a spray bottle, label with date.
Patch test: spray inner elbow once, wait 24 hours; do not use if irritation occurs.
"""


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
