#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

Writes one short line — the real pain of a Friday deploy landing
mid-haircut on Saturday — to /output/entry.txt (1-140 characters,
UTF-8). The line is validated against the gate before writing so a
malformed entry fails loudly instead of reaching the judge.

Revision note (submit pass): output is written atomically via a
temporary file in the same directory, so a judge reading entry.txt
never sees a half-written line if the process is interrupted.
"""

import os
import sys
import tempfile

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


def output_directory():
    """Return /output when present (judge sandbox), else ./output."""
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def write_atomically(path, text):
    """Write text to path atomically via a same-directory temp file.

    mkstemp creates the temp file mode 0600; chmod it to 0644 before
    the rename so the grader (a different user) can read entry.txt.
    """
    directory = os.path.dirname(path)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main():
    text = validate(ENTRY)
    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    write_atomically(path, text)
    sys.stdout.write(text + "\n")
    return path


if __name__ == "__main__":
    main()
