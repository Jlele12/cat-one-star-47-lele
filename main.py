#!/usr/bin/env python3
"""Entry for One-Star Review Written by the Cat (u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91).

Writes one line (max 200 characters) for the judge to /output/entry.txt:
the brief's ask, landed in a single read, grounded and specific. No network,
no randomness: every run writes the same text so both graded runs match
byte for byte.
"""
from pathlib import Path

LINE = """One star: box took two days to arrive, cardboard was mediocre, and then the human moved it to the living room. 2/10, would not nap again."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
