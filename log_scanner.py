#!/usr/bin/env python3
"""Search log files for lines matching one or more regular expressions."""

import argparse
import re
import sys
from pathlib import Path


DEFAULT_PATTERNS = [r"\bERROR\b", r"\bWARN(?:ING)?\b", r"\bCRITICAL\b"]


def scan_file(path: Path, patterns: list[re.Pattern[str]]) -> int:
    """Print matching lines from *path* and return the number of matches."""
    matches = 0
    try:
        with path.open("r", encoding="utf-8", errors="replace") as log:
            for line_number, line in enumerate(log, start=1):
                if any(pattern.search(line) for pattern in patterns):
                    print(f"{path}:{line_number}: {line.rstrip()}")
                    matches += 1
    except OSError as exc:
        print(f"logscan: cannot read {path}: {exc}", file=sys.stderr)
    return matches


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path, help="log files to scan")
    parser.add_argument(
        "-p",
        "--pattern",
        action="append",
        help="regular expression to match (repeatable; defaults to ERROR/WARN/CRITICAL)",
    )
    parser.add_argument("-i", "--ignore-case", action="store_true", help="match case-insensitively")
    args = parser.parse_args()

    flags = re.IGNORECASE if args.ignore_case else 0
    try:
        patterns = [re.compile(value, flags) for value in (args.pattern or DEFAULT_PATTERNS)]
    except re.error as exc:
        parser.error(f"invalid regular expression: {exc}")

    total = sum(scan_file(path, patterns) for path in args.files)
    print(f"Found {total} matching line(s).", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())