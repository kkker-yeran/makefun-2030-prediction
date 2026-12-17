#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes exactly one line (max 160 characters) to /output/entry.txt
by default, or to a path given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

LINE = (
    "By 2030, my fridge will shame my leftovers, my car will need "
    "an update to start, and I'll still say 'circle back' on calls "
    "that could've been emails."
)
MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII for safe judging")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; maximum is {MAX_CHARS}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write a one-line 2030 prediction entry."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
