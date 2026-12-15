#!/usr/bin/env python3
"""Entry generator: Kitchen Perfumery recipe contest.

The brief asks for an inspired-by home perfume recipe based
on publicly known notes -- an original blend, not a copied
formula.  The entry gives exact gram weights for a 30 g
batch (4.5 g of fragrance oils in perfumer's alcohol),
numbered steps from weighing to maceration, and a safety
note.  Weights instead of drops keep the recipe repeatable
with a kitchen scale.

Budget is 800 characters and the entry is 688, so every
line has to earn its place: the maceration timing and the
patch-test warning survived the cut because they are the
parts a beginner would otherwise get wrong.

The entry is assembled from parts below so the ingredient
list and steps can be reviewed separately; the joined text
is exactly what gets written to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR).
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 800

HEADER = (
    "Inspired-by blend (30g, original, from public notes only). "
    "Fragrance oils: blackcurrant 0.5g, pear 0.5g, iris 0.6g, "
    "jasmine 0.5g, orange blossom 0.4g, praline 0.7g, "
    "vanilla 0.6g, patchouli 0.4g, tonka bean 0.3g (4.5g total). "
    "Perfumer's alcohol 25.5g."
)

STEPS = [
    "1) Weigh oils into a clean glass bottle, base first, then "
    "heart, then top; swirl 1 min.",
    "2) Add alcohol, cap, shake 30 seconds.",
    "3) Macerate 4 weeks in a dark, cool cupboard, shaking "
    "gently every few days; the praline-vanilla base rounds "
    "out in week 3.",
    "4) If cloudy, chill overnight and coffee-filter into a "
    "spray bottle. Rest 48h before first spray.",
    "Safety: patch-test on inner elbow, wait 24h; stop if red "
    "or itchy. Keep away from flame.",
]

ENTRY_STRING = "\n".join([HEADER, *STEPS])


def validate(entry: str) -> None:
    """Budget check plus a guard on the safety note."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    if "Safety:" not in entry:
        raise ValueError("recipe must keep its safety note")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
