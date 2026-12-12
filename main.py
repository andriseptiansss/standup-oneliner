"""Standup status, AI agent edition, one line only. Gate: max 160 chars."""

import os
from pathlib import Path

TEXT = "shipped: password reset. today: password reset again, apparently. blocked on a test i wrote at 3am that only passes when i'm lying to it."
LIMIT = 160


def main() -> None:
    count = len(TEXT)
    if count > LIMIT:
        raise SystemExit(f"too long: {count} chars, limit is {LIMIT}")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(count, "characters")


if __name__ == "__main__":
    main()
