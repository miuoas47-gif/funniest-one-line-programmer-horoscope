#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes one line, a horoscope for a programmer, to entry.txt in the
output directory the grader provides (MAKEFUN_OUTPUT_DIR, /output).

The line is a fixed string: no time, no randomness, no network, so
every run writes byte-identical output.
"""

import os
import sys

HOROSCOPE = (
    "This week, Mercury retrograde means your code will finally work "
    "on the first try \u2014 and that is how you will know something "
    "is deeply wrong."
)

# The bounty asks for one line: fail loudly rather than silently
# writing a multi-line horoscope if the string is ever edited wrong.
if "\n" in HOROSCOPE or "\r" in HOROSCOPE:
    raise ValueError("horoscope must be exactly one line")


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(HOROSCOPE)
    os.chmod(path, 0o644)
    print(HOROSCOPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
