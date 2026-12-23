#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text from a parched desk mug begging for a refill.

The mug's single line lives in entry.txt (the one source of truth). This
program reads that line and writes it out byte-for-byte identical on every
run, to the output directory the competition provides. Python 3, stdlib only.
"""

import os
from pathlib import Path


def load_message() -> str:
    """Return the mug's text from entry.txt, sitting next to this script."""
    source = Path(__file__).resolve().parent / "entry.txt"
    # Strip a trailing newline only, so the gate counts exactly the message
    # (1..160 chars) with no stray whitespace of its own.
    return source.read_text(encoding="utf-8").rstrip("\r\n")


def output_path() -> Path:
    """Where the competition wants the artifact written."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    message = load_message()
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the artifact is exactly the message.
    dest.write_text(message, encoding="utf-8")
    print(message)


if __name__ == "__main__":
    main()
