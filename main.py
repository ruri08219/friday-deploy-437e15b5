#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

Writes one short line — the real pain of a Friday deploy landing
mid-haircut on Saturday — to /output/entry.txt (1-140 characters,
UTF-8). The line is validated against the gate before writing so a
malformed entry fails loudly instead of reaching the judge.
"""

import os
import sys

ENTRY = "Deployed Friday; Saturday's page hit halfway through my barber fade — prod rolled back clean, my head got a partial rollback."


def validate(text):
    """Enforce the competition gate: one non-blank line, 1-140 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry length {len(text)} outside 1-140 gate")
    return text


def main():
    text = validate(ENTRY)
    directory = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    sys.stdout.write(text + "\n")
    return path


if __name__ == "__main__":
    main()
