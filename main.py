#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single line in the voice of the last slice of pizza nobody took
to $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output when the variable
is not set).

The line: the slice watches someone seal its box with a promise — "save it
for later" — and the promise itself becomes the punchline, because later
never came. Concrete detail (the lid, the spoken promise), one voice,
punch at the end. No trailing newline: the file is exactly the line.
"""

import os
import sys

# The entry: 79 characters, one line, UTF-8, no trailing newline.
LINE = 'He closed the lid like a coffin and said "save it for later." Later never came.'


def check_line(text):
    """Enforce the competition gate: 1-140 chars, UTF-8, not only whitespace."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be only whitespace or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def resolve_output_dir():
    """Grader output dir, defaulting to /output when unset."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(out_dir, text):
    """Write exactly `text` (no added newline) as UTF-8 bytes."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    return path


def main():
    check_line(LINE)
    path = write_entry(resolve_output_dir(), LINE)
    print("wrote %d characters to %s" % (len(LINE), path), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
