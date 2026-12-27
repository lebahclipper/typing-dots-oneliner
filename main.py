"""Typing Dots, Then Nothing: The One-Liner.

Writes the funniest thought (1-140 characters) while watching someone
type, then stop, to entry.txt in the output directory:
$MAKEFUN_OUTPUT_DIR or $OUTPUT_DIR when set, otherwise /output.

The joke is built from three beats:
  1. the long typing burst, then silence,
  2. the dramatic guess: a breakup novel,
  3. the believable personal detail that undercuts it — his phone
     keeps falling in the toilet, third time this month.
"""

import os
from pathlib import Path

BEATS = (
    "Four minutes of typing, then silence.",
    "Either he's writing my breakup novel,",
    "or his phone fell in the toilet again — third time this month.",
)

ENTRY = " ".join(BEATS)

# Bounty limit: a single line of at most 140 characters.
MAX_CHARS = 140
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def validate(entry: str) -> str:
    """Enforce the bounty limits: one line, 1-140 characters."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_CHARS}"
        )
    return entry


def output_path() -> Path:
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or DEFAULT_OUTPUT_DIR
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / OUTPUT_FILENAME


def main() -> None:
    output_path().write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
