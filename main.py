#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest One-Line Late Excuse.

Writes a single one-line late excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), then reads it back and verifies it strictly.
Standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm late: I took the stairs for my health, met a sofa wedged "
    "on floor three, and spent 18 minutes as unpaid moving crew."
)


def fail(message):
    print(f"verification failed: {message}", file=sys.stderr)
    return 1


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")

    if written != ENTRY:
        return fail("entry.txt does not exactly match the intended entry")
    if "\n" in written or "\r" in written:
        return fail("entry must be a single line")
    if not 1 <= len(written) <= 160:
        return fail(f"entry length {len(written)} is outside 1-160 characters")
    if written != written.strip():
        return fail("entry must not have leading or trailing whitespace")
    for phrase in ("late", "sofa", "floor three", "18 minutes"):
        if phrase not in written:
            return fail(f"entry is missing required phrase: {phrase!r}")

    print(written)
    print(f"{len(written)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
