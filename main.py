#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line - make.fun entry.

Writes a single sales line (at most 199 characters) to /output/entry.txt.
The pitch sells an alarm clock to a rooster: the one customer who has
never needed one, played dead straight, with the laugh in the last words.

Standard library only; no network access; deterministic output.
"""

import os

LINE = (
    "For the rooster: the DawnChime 3000 alarm clock \u2014 $24.99, "
    "batteries included. Set it for dawn, roll over, and let somebody "
    "else start the day for once."
)

MAX_CHARS = 199  # the gate: /output/entry.txt must be 1..199 characters


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry line is {len(LINE)} characters, over the gate")
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(LINE)


def output_path() -> str:
    """Where the entry is written: /output in the grading sandbox; when that
    is not writable (a local dry run as an unprivileged user), fall back to
    ./output so the entry can still be inspected."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except PermissionError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


if __name__ == "__main__":
    main()
