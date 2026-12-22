#!/usr/bin/env python3
"""Houseplant performance review — one funny line for a make.fun free Mini.

The brief asks for exactly one funny line: the annual performance review
your houseplant would file on you, based on watering, light, yellowing,
and absences, written in corporate appraisal vocabulary.

This program validates the line (a single line, at most 280 characters
to be safe), writes it to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (defaulting
to ``/output``), prints the line to stdout, and reports the character
count on stderr.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Performance review: shows up fortnightly with water, moved me from "
    "sunlight to a hallway, and still expects growth; recommend immediate "
    "transfer to a grandmother."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    """Raise ValueError unless *line* is one clean line within budget.

    Beyond non-empty / single-line / length checks, the line must not
    carry leading or trailing whitespace or tab characters, so the file
    written to ``entry.txt`` is exactly the reviewed sentence and
    nothing else.
    """
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line, without tabs")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )


def main() -> int:
    validate(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    print(f"characters: {len(LINE)}", file=sys.stderr)
    print(f"wrote: {entry_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
