#!/usr/bin/env python3
"""One-line entry: Your Phone at 3% (make.fun).

Writes exactly one line -- no trailing newline -- to /output/entry.txt
(or $OUTPUT_PATH, or the first command-line argument).
"""

import os
import sys

ENTRY = "I survived a thousand drops, two toilets, and one toddler, only to die at 3% because nobody in this house owns a charger."

EXPECTED_LEN = 121


def main(argv):
    if len(ENTRY) != EXPECTED_LEN:
        print(
            "error: entry is %d characters, expected exactly %d "
            "(gate: 1-140 characters, single line)" % (len(ENTRY), EXPECTED_LEN),
            file=sys.stderr,
        )
        return 1
    if not ENTRY.strip():
        print("error: entry is empty or whitespace only", file=sys.stderr)
        return 1
    out_path = argv[1] if len(argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
