#!/usr/bin/env python3
"""Write one deadpan status update to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Status: day three of the five-minute task, and I have stopped saying "
    "'almost done' out loud because the task keeps taking it as encouragement."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
