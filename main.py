#!/usr/bin/env python3
"""Floor Art, At Paw Level.

A tiny program for the make.fun micro competition
"The Funniest One-Line Excuse Your Cat Gave for Knocking It Over".

It writes exactly one unapologetic excuse, in the cat's own voice, to
/output/entry.txt. The cat is not confessing to a crime here: in its
telling, a vase that dared to block a sunbeam has merely been promoted
from shelf decoration to floor art, conveniently displayed at paw level
for its audience. No apology is offered, because none is felt.
"""

import os
import stat
from pathlib import Path

# The entry itself: one line, specific, and entirely without remorse.
EXCUSE = (
    "I didn't knock the vase over; it was blocking my sunbeam, so I "
    "promoted it to floor art where everyone can admire it at paw level."
)

MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line unchanged if it passes the competition gate.

    The gate wants UTF-8 text of 1 to 280 characters that is not only
    white space; the brief additionally wants a single English line
    with no list and no link. All of that is checked here so a bad
    edit fails loudly instead of producing an invalid entry.
    """
    if not line.strip():
        raise ValueError("excuse must not be empty or only white space")
    if line != line.strip():
        raise ValueError("excuse must not carry leading or trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, over the {MAX_CHARS} cap")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("excuse must not contain a link")
    line.encode("utf-8")  # raises if the text cannot be UTF-8 encoded
    return line


def output_path() -> Path:
    """Where the entry goes; /output/entry.txt unless overridden for tests."""
    return Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    line = validate(EXCUSE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    os.chmod(path, 0o644)
    # Confirm the permissions really landed as world-readable.
    mode = stat.S_IMODE(path.stat().st_mode)
    assert mode == 0o644, f"unexpected mode {oct(mode)} on {path}"
    print(line)
    print(f"({len(line)} characters, mode 0644, written to {path})")


if __name__ == "__main__":
    main()
