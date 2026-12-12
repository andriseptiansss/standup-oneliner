#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Revised: standup shorthand up front, punch saved for the end.
Writes the line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Gate from RULES.txt: UTF-8, 1 to 160 characters.
"""

import os
from pathlib import Path

LINE = (
    "shipped: password reset. today: password reset again, apparently. "
    "blocked on a test i wrote at 3am that only passes when i'm lying to it."
)

MIN_LEN = 1
MAX_LEN = 160


def main() -> None:
    if not MIN_LEN <= len(LINE) <= MAX_LEN or not LINE.strip():
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(LINE)}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
