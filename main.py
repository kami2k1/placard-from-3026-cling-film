#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

A single-sentence museum wall card from the year 3026, written deadpan,
explaining one ordinary 2026 household object -- cling film -- to future
archaeologists. The program writes the placard text to /output/entry.txt.
"""

import os

# The placard: one sentence, 1-280 characters, deadpan curatorial voice.
ENTRY_TEXT = (
    "Cling film, 2026: a transparent plastic sheet, torn from a cardboard "
    "box by a serrated metal edge, that clung to itself far more faithfully "
    "than to any bowl it was ever meant to seal."
)

# Second revision: guard the 1–280 char, single-sentence placard gate.
assert 1 <= len(ENTRY_TEXT) <= 280 and ENTRY_TEXT.count(".") == 1


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)
    print(f"({len(ENTRY_TEXT)} characters)")


if __name__ == "__main__":
    main()
