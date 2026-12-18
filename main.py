#!/usr/bin/env python3
"""Beginner DIY perfume inspired by the public notes of Black Opium.

A house judge reads the single recipe text from /output/entry.txt.  The
program writes the recipe there (and prints it for a plain local run).
"""
from pathlib import Path

RECIPE = """Black Opium-inspired beginner perfume (10 ml)

Notes: black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli, cedar.

Ingredients (grams, 10 ml batch):
- Perfumer's alcohol (190 proof): 6.0 g
- Coffee absolute: 0.30 g
- Vanilla absolute: 0.40 g
- Jasmine absolute: 0.20 g
- Orange blossom (neroli) oil: 0.15 g
- Pear accord: 0.25 g
- Pink pepper oil: 0.10 g
- Patchouli oil: 0.12 g
- Cedarwood oil: 0.18 g
- Distilled water: 2.30 g

Steps:
1. Sanitize glassware; wear gloves, work ventilated.
2. Weigh alcohol first, then absolutes and oils into a vial; swirl 2 min.
3. Add water last, cap, shake gently.
4. Macerate 4 weeks in a cool dark place, shake weekly.
5. Cure 2 more weeks, then filter into a bottle (6 weeks total).

Patch test: 1 drop on inner forearm, cover 24 h; no redness or itching before
wider use. Do not ingest; keep from eyes and flame. Pregnant, nursing, or on
medication? Ask a clinician first."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
