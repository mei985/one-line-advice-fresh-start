#!/usr/bin/env python3
"""Single-line entry for the make.fun bounty
"One Line, Anyone: Advice for a Fresh Start".

The script has one job: check the advice line below against the
bounty rules, then write it into entry.txt inside the directory
named by MAKEFUN_OUTPUT_DIR. It makes no network calls, takes no
arguments, and uses nothing beyond the standard library. Running it
again simply rewrites the same file with the same text.

The advice itself is the whole entry: pick something small enough
to finish today, finish it, and let that finished thing stand as
the first brick of the life being built.
"""

import os
import sys

# The advice line. 114 characters, no trailing newline — the file
# receives exactly this text and nothing else.
ADVICE = "Finish one small thing you promised yourself today, and let that kept promise be the first brick of your new life."

# Longest a one-line entry may be, per the bounty rules.
MAX_CHARS = 120


def die(message):
    """Report the problem on stderr and exit nonzero."""
    print("error: " + message, file=sys.stderr)
    return 1


def check_line(line):
    """Run the entry line through every rule; return an error or None.

    The line must be present, have no stray space at either end,
    fit inside the character limit, and contain no line breaks.
    """
    if not line:
        return "the advice line is empty"
    if line != line.strip():
        return "the advice line starts or ends with whitespace"
    if len(line) > MAX_CHARS:
        return "the advice line is %d characters, over the %d limit" % (
            len(line),
            MAX_CHARS,
        )
    if "\n" in line or "\r" in line:
        return "the advice line contains a line break"
    return None


def save_line(out_dir, line):
    """Store the line as entry.txt inside out_dir.

    Returns None on success, or an error string if out_dir turns
    out to be a file rather than a directory.
    """
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        return "MAKEFUN_OUTPUT_DIR is a file, not a directory: %s" % out_dir
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return die("MAKEFUN_OUTPUT_DIR is not set")

    problem = check_line(ADVICE)
    if problem is not None:
        return die(problem)

    problem = save_line(out_dir, ADVICE)
    if problem is not None:
        return die(problem)

    return 0


if __name__ == "__main__":
    sys.exit(main())
