#!/usr/bin/env python3
"""Write one line: the funniest excuse for being late.

The program writes exactly one line of text (103 characters) to
/output/entry.txt. The excuse is fixed: it was chosen once, while
writing this program, and is written verbatim on every run.

Why this excuse: it is dry and specific instead of a generic
template like "traffic was bad". A neighbour's parrot that has
learned the alarm sound and keeps snoozing it is a small, domestic
absurdity with a clear loser — today, the parrot finally won.
"""

import os
from pathlib import Path

# The excuse in two beats: the setup states the absurd premise, the
# punchline names the loser. Joined with "; " they read as one line.
SETUP = "My neighbour's parrot learned my alarm sound and has been snoozing it for a week"
PUNCHLINE = "today it finally won."

MAX_CHARS = 120


def build_excuse() -> str:
    """Compose the single-line excuse from its two beats."""
    return SETUP + "; " + PUNCHLINE


def validate(text: str) -> str:
    """Return the excuse unchanged, or fail if it breaks the gate."""
    text = text.strip()
    if not text:
        raise ValueError("excuse must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError("excuse must be 1-120 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return text


def output_dir() -> Path:
    """The directory the entry is written to (/output by default)."""
    directory = Path(os.environ.get("OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def write_entry(text: str, directory: Path) -> Path:
    """Write the excuse as one line and keep it world-readable."""
    out = directory / "entry.txt"
    out.write_text(text + "\n", encoding="utf-8")
    # The grader reads this file: keep it world-readable whatever the
    # sandbox umask is (a secure temp file can otherwise leave it 0600).
    os.chmod(out, 0o644)
    return out


def main() -> None:
    write_entry(validate(build_excuse()), output_dir())


if __name__ == "__main__":
    main()
