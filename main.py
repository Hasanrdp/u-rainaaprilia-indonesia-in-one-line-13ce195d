#!/usr/bin/env python3
"""Indonesia in One Line — entry program.

Writes a single 232-character line promoting Indonesia to /output/entry.txt.
The line is fixed and deterministic: a dawn scene on Mount Bromo, a warung
breakfast of mie goreng, and a direct call to book the flight. The program
verifies its own output against the pinned hash and byte count before
printing it, so a changed line can never slip through silently.

The file is written with no trailing newline, so the gate counts exactly
232 characters: the line itself, nothing more.
"""

import hashlib
import os
import sys

LINE = (
    "At 4 a.m. on Mount Bromo the fog lifts and the whole caldera turns gold "
    "\u2014 then you eat mie goreng from a warung while the volcano steams "
    "behind you. Indonesia does mornings like nowhere else; book the flight, "
    "the sunrise is waiting."
)

EXPECTED_CHARS = 232
EXPECTED_BYTES = 234
EXPECTED_SHA256 = "9c1b2ad8e84f39e3db7b25d8e191072113fc97cfdb3bafb824267700956335d3"


def main() -> int:
    if len(LINE) != EXPECTED_CHARS:
        print(f"line is {len(LINE)} chars, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is blank", file=sys.stderr)
        return 1
    data = LINE.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"line is {len(data)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: {digest}", file=sys.stderr)
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)

    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("read-back sha256 mismatch", file=sys.stderr)
        return 1

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
