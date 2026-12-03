#!/usr/bin/env python3
"""The One Percent Excuse.

Writes the single-line excuse a laptop gives as it dies at one percent
battery to /output/entry.txt.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space, exactly one line.
"""

import os

LINE = "The tests are back and it's terminal: one percent, no cure, and I've named the screensaver as my next of kin."

MAX_CHARS = 200
MIN_CHARS = 1


def validate(line):
    """Check one line against the gate before anything is written."""
    assert line == line.strip(), "no leading/trailing whitespace"
    assert "\n" not in line, "must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, f"char count {len(line)}"
    assert line.strip(), "must not be only whitespace"
    return line


def main():
    line = validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Read it back and re-validate: what the grader gates is the file,
    # so the program refuses to report success unless the bytes on disk
    # are exactly the validated line.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == line, "round-trip mismatch"
    validate(written)
    # Exact ties on judge win rate break by smaller text first (RULES.txt),
    # so report both char and byte counts: here they are equal (plain ASCII).
    print(f"{line} ({len(line)} chars, {len(line.encode('utf-8'))} bytes, "
          f"{len(line.split())} words)")


if __name__ == "__main__":
    main()
