#!/usr/bin/env python3
"""
make.fun entry: "The Resolution I Already Broke: One Funny Line"

Writes one funny line (<=160 chars, UTF-8, not only whitespace) to
/output/entry.txt naming a New Year's resolution the writer already
broke, and how.

Authored fresh for this bounty; no external joke lifted verbatim.
"""
import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MAX_CHARS = 160


def build_line() -> str:
    """Return the single joke line for this entry.

    Kept as a pure function (no I/O) so it can be unit-tested in isolation
    from the filesystem side effect in main().
    """
    line = (
        "My resolution was 'no spending on takeout.' "
        "I broke it ordering takeout to celebrate finishing my grocery list app."
    )
    return line


def validate(line: str) -> str:
    """Enforce the gate's own rules before we ever write the file:
    1-160 chars, UTF-8 encodable, not only whitespace.
    Raises ValueError if the line would fail the gate.
    """
    if line is None:
        raise ValueError("line is None")
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError(f"line length {len(line)} out of bounds 1..{MAX_CHARS}")
    if line.strip() == "":
        raise ValueError("line is only whitespace")
    line.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return line


def write_entry(line: str) -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


def main() -> None:
    line = validate(build_line())
    write_entry(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
