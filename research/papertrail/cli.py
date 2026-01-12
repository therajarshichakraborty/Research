"""Command-line interface for papertrail."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .store import DEFAULT_PATH, Store


def cmd_add(store: Store, args) -> int:
    from .bib import load_bibtex

    added = 0
    for path in args.files:
        for paper in load_bibtex(Path(path).read_text(encoding="utf-8")):
            paper.tags = sorted(set(paper.tags) | set(args.tag or []))
            if store.add(paper):
                added += 1
            else:
                print(f"skip: {paper.key} already in library")
    store.save()
    print(f"added {added} paper(s)")
    return 0


def cmd_list(store: Store, args) -> int:
    papers = store.with_tag(args.tag) if args.tag else list(store)
    for p in papers:
        authors = p.authors[0] + (" et al." if len(p.authors) > 1 else "") if p.authors else "?"
        print(f"{p.key:<32} {p.year or '----'}  {authors:<24} {p.title}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="papertrail", description="Track the papers you read.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--library", type=Path, default=DEFAULT_PATH, help="path to library.json")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("add", help="import papers from BibTeX files")
    p.add_argument("files", nargs="+")
    p.add_argument("-t", "--tag", action="append", help="tag to apply to imported papers")
    p.set_defaults(func=cmd_add)
    p = sub.add_parser("list", help="list papers in the library")
    p.add_argument("-t", "--tag", help="only papers with this tag")
    p.set_defaults(func=cmd_list)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    store = Store(args.library)
    return args.func(store, args)


if __name__ == "__main__":
    sys.exit(main())
