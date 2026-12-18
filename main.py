#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes a single one-sentence entry to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR, then /output.
Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "At 12:04 my first trip was for water, my second for 'one bite' of "
    "Nonna's lasagna, and my third was to wash the fork, because even I "
    "needed evidence a civilized person had been there."
)

MAX_CHARS = 280


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def validate_entry(text: str) -> str:
    """Return the stripped entry, raising ValueError if it breaks the gate.

    The gate requires UTF-8 text of 1 to 280 characters that is not only
    white space; the brief asks for exactly one sentence, so the entry
    must end with a full stop and contain no other sentence terminator.
    """
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty or only white space")
    if not 1 <= len(stripped) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(stripped)}"
        )
    if not stripped.endswith("."):
        raise ValueError("entry must be one sentence ending with a full stop")
    body = stripped[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    return stripped


def main() -> None:
    entry = validate_entry(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
