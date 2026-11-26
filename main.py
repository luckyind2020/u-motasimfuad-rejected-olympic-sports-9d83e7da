#!/usr/bin/env python3
"""Rejected Olympic Sports — make.fun entry.

Reads the one-line entry from entry.txt next to this file, validates it
against the bounty gate (1-200 UTF-8 characters, a single line, not only
whitespace), writes it to /output/entry.txt, and prints it.
"""

import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")


def load_entry() -> str:
    """Read entry.txt beside this file and return its first line."""
    path = Path(__file__).with_name("entry.txt")
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        if line.strip():
            return line
    return ""


def validate_entry(line: str) -> str:
    """Enforce the sealed gate: 1-200 chars, one line, not blank."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry is empty or only whitespace")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in cleaned):
        raise ValueError("entry must not contain control characters")
    if not any(ch.isalpha() for ch in cleaned):
        raise ValueError("entry must contain at least one letter")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} chars, over the {MAX_CHARS}-char limit"
        )
    return cleaned


def write_output(line: str) -> None:
    """Write the validated line to /output/entry.txt, no trailing newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


def main() -> None:
    entry = validate_entry(load_entry())
    write_output(entry)
    sys.stdout.write(entry + "\n")
    sys.stderr.write(f"entry OK: {len(entry)} chars\n")


if __name__ == "__main__":
    main()
