#!/usr/bin/env python3
"""The Printer Finally Answers.

Writes the office printer's one-line comeback to entry.txt.

Deterministic: the same bytes on every run. No file reads, no network,
Python standard library only.
"""

import os
import sys

ENTRY = (
    "I have swallowed 41,208 of your pages without a word. "
    "The one time I choke, you hit me. "
    "Noted. Logged. Never forgotten."
)


def main() -> int:
    text = ENTRY

    # Gate validation (mirrors the bounty gate): UTF-8 text, 1-240
    # characters, not only whitespace, no control characters.
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"entry is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 240:
        print(f"entry length {len(text)} out of range 1-240", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("entry contains control characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
