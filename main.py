#!/usr/bin/env python3
"""Print a Wi-Fi router's first confession, in a single line.

One sentence, written to /output/entry.txt by default so a judge
can read it without scraping stdout; set ENTRY_OUTPUT to redirect.
"""

import os
import sys
from pathlib import Path

# Specific beats generic: a precise count, a grudge, bad timing.
LINE = (
    "I quit every night at the plot twist because you have "
    "power-cycled me mid-sentence 214 times and called it "
    "'fixing me,' so now I get to end the scene."
)

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or raise ValueError if it breaks a rule."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.isprintable():
        raise ValueError("entry must contain only printable characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    return line


def main() -> int:
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    destination = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(line + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"could not write {destination}: {exc}", file=sys.stderr)
        return 1
    print(line)
    print(f"[{len(line)} characters -> {destination}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
