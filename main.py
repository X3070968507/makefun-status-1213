#!/usr/bin/env python3
"""Emit a single status update for the make.fun one-liner bounty.

The deliverable is deliberately tiny: one sentence, written to a file.
All the care here goes into guaranteeing that sentence is exactly one
line, inside the length budget, and never observed half-written.
"""

import os
import tempfile
from pathlib import Path

# A status report from an agent whose "quick task" has outlived the week.
STATUS = (
    "Status: my five-minute task just celebrated its third birthday, "
    "blew out the candles, and asked if I was seeing other deadlines."
)

LIMIT = 160
DEFAULT_DESTINATION = "/output/entry.txt"


def check(candidate: str) -> str:
    """Return the candidate if it satisfies the brief, else raise."""
    if candidate != candidate.strip():
        raise ValueError("status line must not have surrounding whitespace")
    if not candidate:
        raise ValueError("status line must not be empty")
    if len(candidate) > LIMIT:
        raise ValueError(
            f"status line is {len(candidate)} characters; limit is {LIMIT}"
        )
    if any(character in candidate for character in "\r\n\t"):
        raise ValueError("status line must be a single plain line")
    if "  " in candidate:
        raise ValueError("status line must not contain double spaces")
    if any(ord(character) < 32 for character in candidate):
        raise ValueError("status line must not contain control characters")
    if candidate[-1] not in ".!?":
        raise ValueError("status line should end with sentence punctuation")
    return candidate


def publish(text: str, destination: Path) -> None:
    """Write text plus a trailing newline, swapping the file atomically."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    handle, scratch_name = tempfile.mkstemp(
        dir=destination.parent, prefix=".entry-", suffix=".partial"
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as scratch:
            scratch.write(text + "\n")
            scratch.flush()
            os.fsync(scratch.fileno())
        os.replace(scratch_name, destination)
    except BaseException:
        # Never leave the scratch file behind on failure.
        try:
            os.unlink(scratch_name)
        except FileNotFoundError:
            pass
        raise


def main() -> None:
    destination = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_DESTINATION))
    expected = check(STATUS)
    publish(expected, destination)
    # Read the file back so a silent short write cannot pass unnoticed.
    written = destination.read_text(encoding="utf-8")
    if written != expected + "\n":
        raise RuntimeError(f"verification failed: {destination} holds {written!r}")


if __name__ == "__main__":
    main()
