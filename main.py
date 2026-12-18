#!/usr/bin/env python3
"""Write one deadpan status update to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Update: the five-minute task and I agreed to see other deadlines, yet "
    "somehow we are both still here, sharing one blinking cursor."
)


MAX_CHARS = 160


def validate(line: str) -> str:
    """Enforce the bounty gate: one non-blank line of 1-160 characters."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    return line


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file so a reader never sees a partial line.
    tmp = output.with_suffix(output.suffix + ".tmp")
    tmp.write_text(validate(LINE) + "\n", encoding="utf-8")
    tmp.replace(output)


if __name__ == "__main__":
    main()
