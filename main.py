#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint — make.fun entry.

Writes the houseplant's one-line complaint text message to
/output/entry.txt (falling back to ./output/entry.txt when /output
cannot be created or written). Deterministic, stdlib only, no network.
"""

import os
import sys

LINE = "day 7: I licked condensation off your window to survive while you dusted the fake plant for guests. The fake one. It doesn't even have roots."


def write_entry() -> str:
    for directory in ("/output", os.path.join(".", "output")):
        path = os.path.join(directory, "entry.txt")
        try:
            os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(LINE)
            # The grader reads /output as another user: keep it readable.
            os.chmod(path, 0o644)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> int:
    if not (1 <= len(LINE) <= 160):
        print(f"line length {len(LINE)} out of range 1-160", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    path = write_entry()
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
