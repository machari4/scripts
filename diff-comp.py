#!/usr/bin/env python3
"""
Find common and differing lines between two newline-delimited text files.

Modes:
  a-only  Values present in FILE_A but not FILE_B (default).
  b-only  Values present in FILE_B but not FILE_A.
  common  Values present in both files.

Blank lines are ignored, surrounding whitespace is stripped, and duplicate
values are collapsed (set semantics). 

Comparisons are case-sensitive.
"""

import argparse
import sys
from pathlib import Path


def read_values(file_path: Path) -> set[str]:
    """Read non-empty, stripped lines from a file into a set."""
    with file_path.open("r", encoding="utf-8-sig") as file:
        return {line.strip() for line in file if line.strip()}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Compare two newline-delimited files and print selected values."
    )
    parser.add_argument("file_a", type=Path, help="First input file")
    parser.add_argument("file_b", type=Path, help="Second input file")
    parser.add_argument(
        "-m",
        "--mode",
        choices=("a-only", "b-only", "common"),
        default="a-only",
        help=(
            "Comparison mode: a-only (A not in B), "
            "b-only (B not in A), or common (in both). "
            "Default: a-only."
        ),
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        values_a = read_values(args.file_a)
        values_b = read_values(args.file_b)
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))

    if args.mode == "a-only":
        result = values_a - values_b
    elif args.mode == "b-only":
        result = values_b - values_a
    else:
        result = values_a & values_b

    for value in sorted(result):
        print(value)

    return 0


if __name__ == "__main__":
    sys.exit(main())
