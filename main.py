#!/usr/bin/env python3
"""One line about a one-typo refactor across 214 files.

The program prints the entry line and saves that same line to
entry.txt in the directory the grader names (or beside this file
when run by hand), so the judge can compare the file even if it
never watches stdout.
"""

import os
import sys

TYPO = "recieve"  # the misspelling, deliberate: "receive" spelled wrong
FILE_COUNT = 214

# The line is assembled from its parts so the joke's pieces stay
# visible: the fix, the scale, and the reviewer's surrender.
ENTRY_LINE = (
    f"I fixed one typo \u2014 '{TYPO}' \u2014 in {FILE_COUNT} files, and "
    "the pull request was so enormous the reviewer approved it out "
    "of sheer fear rather than understanding."
)


def output_dir():
    """Where entry.txt goes: the grader's folder, else this file's folder."""
    chosen = os.getenv("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return os.path.dirname(os.path.abspath(__file__))


def write_entry(folder):
    """Write the entry line to entry.txt inside folder; return the path."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(ENTRY_LINE + "\n")
    return target


def read_entry(target):
    """Read entry.txt back and hand back the line without its newline."""
    with open(target, "r", encoding="utf-8") as stream:
        return stream.read().rstrip("\n")


def check_line(line):
    """Check the finished line against the bounty limits; return a reason or None."""
    words = line.split()
    if not 20 <= len(words) <= 45:
        return f"word count {len(words)} outside 20-45"
    if not 100 <= len(line) <= 300:
        return f"char count {len(line)} outside 100-300"
    # Exactly one sentence: a single full stop, at the very end.
    if line.count(".") != 1 or not line.endswith("."):
        return "line must be exactly one sentence"
    if "214" not in line or TYPO not in line:
        return "line must name the typo and the 214 files"
    return None


def run():
    folder = output_dir()
    problem = check_line(ENTRY_LINE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    # One line only: a stray newline would hand the judge two lines
    # instead of one, so refuse before anything is written.
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    target = write_entry(folder)
    # The stored copy has to be exactly the printed line, or the run
    # is a failure even if the print looked fine.
    if read_entry(target) != ENTRY_LINE:
        print("error: entry.txt does not match the entry line", file=sys.stderr)
        return 1
    print(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(run())
