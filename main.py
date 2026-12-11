#!/usr/bin/env python3
"""One-line recipe writer for make.fun's 3-ingredient bounty.

The program writes a single recipe line -- three cheap ingredients plus
the one small trick that makes it taste expensive -- to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The line is a fixed constant, so every run in the grader's sandbox
produces byte-identical output: no network, no randomness, no clock,
no files read besides this one. Only the Python standard library is used.
"""

import os
import sys

# The recipe line: spaghetti, pecorino and black pepper, lifted by the
# starchy pasta water that melts the cheese into a glossy silk sauce.
# 158 characters, inside the competition's 1-160 gate; pure ASCII.
RECIPE = (
    "Spaghetti, pecorino and black pepper: toss hot pasta in starchy "
    "water until the cheese melts into a glossy silk sauce - "
    "cacio e pepe, no cream, just patience."
)

MAX_CHARS = 160


def main() -> int:
    line = RECIPE
    if not line.strip() or len(line) > MAX_CHARS:
        print(
            "recipe line fails the 1-%d character gate: %d characters"
            % (MAX_CHARS, len(line)),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file holds exactly the judged line.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # The grader reads the file as another user: world-readable.
    os.chmod(path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
