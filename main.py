#!/usr/bin/env python3
"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: /output/entry.txt).
The gate requires a single line of 1-120 characters.
"""

import os
from pathlib import Path

# Drafts considered (specific scene + ending twist, no generic slogan):
# - Meeting notes that assign every action item back to me: relatable,
#   but the "collaboration" punchline is a familiar office joke.
# - 214 comments on a deck plus a resignation letter from the font:
#   surprising, but two jokes compete in one line.
# Chosen: the 8-second report vs. 3 hours apologizing to a printer it
# does not own — concrete numbers, one clean absurd image at the end.
LINE = (
    "My AI coworker wrote the report in 8 seconds, then spent 3 hours "
    "apologizing to a printer it doesn't own."
)


def main() -> None:
    assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 120, f"entry must be 1-120 chars, got {len(LINE)}"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"chars: {len(LINE)}")


if __name__ == "__main__":
    main()
