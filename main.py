#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 television remote control.

Entry for make.fun bounty
u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae
("Placard from 3026: Explain a 2026 Household Object to Future Archaeologists").

The program writes one single sentence of museum copy to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` in the grading
sandbox). The gate requires UTF-8 text of 1 to 280 characters, not only
whitespace, so the placard is written exactly, with no trailing newline.

``python3 main.py --verify`` writes the entry and then reads it back,
checking the gate conditions against the file itself rather than the
in-memory string. Default behaviour (no flags) is unchanged.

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


def check_gate(text: str) -> str | None:
    """Return an error message if ``text`` fails the bounty gate, else None."""
    if not (1 <= len(text) <= 280):
        return f"placard is {len(text)} characters, outside the 1-280 gate"
    if text.strip() != text or text.count(".") != 1 or not text.endswith("."):
        return "placard must be exactly one sentence"
    return None


def main(argv: list[str] | None = None) -> int:
    verify = argv is not None and "--verify" in argv
    text = PLACARD
    # Gate check, kept local so a bad edit fails loudly instead of silently
    # shipping an invalid entry: 1 to 280 characters, one sentence.
    error = check_gate(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    if verify:
        # Read the file back and re-check the gate against what was
        # actually written, so a write/encoding fault cannot slip through.
        with open(out_path, encoding="utf-8", newline="") as fh:
            written = fh.read()
        error = check_gate(written)
        if error is not None or written != text:
            print(f"verify failed for {out_path}: {error or 'mismatch'}",
                  file=sys.stderr)
            return 1
        print(f"verified {out_path}: {len(written)} characters, "
              "one sentence, no trailing newline")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
