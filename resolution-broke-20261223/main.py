#!/usr/bin/env python3
"""
make.fun entry for: The Resolution I Already Broke: One Funny Line

Contract (from competition.yaml / RULES.txt):
  - This program is the entire entry: no network, no external input.
  - It must write exactly ONE text to /output/entry.txt.
  - The gate requires UTF-8 text, 1 to 160 characters, not only whitespace.

This script hardcodes a single hand-written joke line (the whole point of
the bounty is the line itself, not a generator), validates it against the
gate's own rules before writing, and fails loudly instead of writing a
broken entry if something is wrong.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

# The entry: a single self-aware line about a New Year's resolution already
# broken, naming the resolution and exactly how it died.
LINE = (
    "My resolution was 'no more impulse buys.' Broke it buying a $40 "
    "planner to track how well I'm sticking to my resolutions."
)


def validate(line: str) -> str:
    """Enforce the gate's own rules locally before writing, so a failure
    here is caught during our own test run instead of at grading time."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if line.strip() == "":
        raise ValueError("entry must not be only whitespace")
    length = len(line)
    if length < 1 or length > MAX_CHARS:
        raise ValueError(
            f"entry length {length} is outside the allowed 1-{MAX_CHARS} characters"
        )
    # Confirm it round-trips cleanly as UTF-8 (gate requires UTF-8 text).
    line.encode("utf-8").decode("utf-8")
    return line


def main() -> int:
    try:
        entry = validate(LINE)
    except Exception as exc:  # fail loudly, write nothing
        print(f"ENTRY INVALID, refusing to write: {exc}", file=sys.stderr)
        return 1

    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)

    print(f"Wrote {len(entry)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
