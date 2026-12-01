#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 television remote control.

Entry for make.fun bounty
u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae
("Placard from 3026: Explain a 2026 Household Object to Future Archaeologists").

The program writes one single sentence of museum copy to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` in the grading
sandbox). The gate requires UTF-8 text of 1 to 280 characters, not only
whitespace, so the placard is written exactly, with no trailing newline.

No dependencies, no network, deterministic.
"""

import os
import sys

# The placard itself: one sentence, 270 characters, flat curatorial voice.
# Object: the 2026 television remote control. Its habits, named concretely:
# black plastic, two cylindrical batteries, rubber buttons worn smooth by a
# single thumb, summoning pictures from across the room, and its long
# residence between the sofa cushions. The absurdity sits in the facts;
# the label never winks.
PLACARD = (
    "Television remote control, 2026: a palm-sized slab of black plastic "
    "fed by two cylindrical batteries, its rubber buttons worn smooth by "
    "a single thumb, which summoned moving pictures from across the room "
    "and spent much of its working life lost between the sofa cushions."
)


def main() -> int:
    text = PLACARD
    # Gate check, kept local so a bad edit fails loudly instead of silently
    # shipping an invalid entry: 1 to 280 characters, one sentence.
    if not (1 <= len(text) <= 280):
        print(f"placard is {len(text)} characters, outside the 1-280 gate",
              file=sys.stderr)
        return 1
    if text.strip() != text or text.count(".") != 1 or not text.endswith("."):
        print("placard must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
