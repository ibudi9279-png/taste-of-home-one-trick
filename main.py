#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick entry.

Candidate selection: I drafted ten home-dish lines (rendang/fried-rice style
openers were discarded first as the field's obvious cluster, along with
martabak manis, pisang goreng, bakso, sate ayam, nasi uduk, bubur ayam,
perkedel and sop buntut). Klepon won because the sensory payoff is physical
and immediate -- steaming pandan dough, salted coconut, a molten centre that
bursts -- while the trick is countable and doable at home: a frozen 5g gula
melaka cube sealed inside 12g of dough, boiled 30 seconds past floating so
the sugar melts without leaking. The closing sink warning grows out of that
burst rather than sitting on top as a bolted-on joke, and the line uses
nearly the full 200-character gate for the consequence beat.

Writes the single line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
with no trailing newline.
"""
import os
import sys

LINE = (
    "Mum's klepon, still steaming: seal a frozen 5g gula melaka cube inside "
    "12g pandan dough, boil 30 seconds past floating, roll in salted coconut "
    "— chewy, molten; eat the first over the sink or wear it."
)


def validate(text: str) -> None:
    """Gate guard: 1-200 characters, non-blank, single line.

    Revised after the first test run: also reject padded text (leading or
    trailing whitespace would waste gate characters and read as a template)
    and require a digit, so the specific, countable trick (5g / 12g /
    30 seconds) can never be edited out unnoticed.
    """
    if not text.strip() or text != text.strip():
        sys.exit(1)
    if len(text) < 1 or len(text) > 200:
        sys.exit(1)
    if "\n" in text or "\r" in text:
        sys.exit(1)
    if not any(ch.isdigit() for ch in text):
        sys.exit(1)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
