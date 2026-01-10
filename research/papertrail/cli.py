"""Command-line interface for papertrail."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .store import DEFAULT_PATH, Store


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="papertrail", description="Track the papers you read.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--library", type=Path, default=DEFAULT_PATH, help="path to library.json")
    sub = parser.add_subparsers(dest="command", required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    store = Store(args.library)
    return args.func(store, args)


if __name__ == "__main__":
    sys.exit(main())
