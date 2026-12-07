"""Command-line interface for release metadata validation."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from release_validator.validator import validate_release_metadata


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate a JSON file containing GitHub release metadata."
    )
    parser.add_argument(
        "file", type=Path, help="Path to the release metadata JSON file"
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        metadata = json.loads(args.file.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"error: file not found: {args.file}", file=sys.stderr)
        return 2
    except UnicodeDecodeError:
        print(f"error: file is not valid UTF-8: {args.file}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"error: could not read file {args.file}: {exc}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(
            f"error: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}",
            file=sys.stderr,
        )
        return 2

    issues = validate_release_metadata(metadata)
    if issues:
        for issue in issues:
            print(f"- {issue}", file=sys.stderr)
        return 1

    print(f"Valid release metadata: {args.file}")
    return 0
