"""Command-line interface for papertrail."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .models import STATUSES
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
    if args.status:
        papers = [p for p in papers if p.status == args.status]
    sort_keys = {"key": lambda p: p.key, "title": lambda p: p.title.lower(), "added": lambda p: p.added}
    if args.sort in sort_keys:
        papers = sorted(papers, key=sort_keys[args.sort])
    for p in papers:
        authors = p.authors[0] + (" et al." if len(p.authors) > 1 else "") if p.authors else "?"
        mark = {"to-read": " ", "reading": "~", "done": "x"}[p.status]
        print(f"[{mark}] {p.key:<32} {p.year or '----'}  {authors:<24} {p.title}")
    return 0


def cmd_tag(store: Store, args) -> int:
    paper = store.get(args.key)
    if paper is None:
        print(f"no such paper: {args.key}", file=sys.stderr)
        return 1
    tags = set(paper.tags) | set(args.add)
    tags -= set(args.remove or [])
    paper.tags = sorted(tags)
    store.save()
    print(f"{paper.key}: {', '.join(paper.tags) or '(no tags)'}")
    return 0


def cmd_search(store: Store, args) -> int:
    results = store.search(" ".join(args.query))
    for p in results:
        print(f"{p.key:<32} {p.title}")
    if not results:
        print("no matches")
    return 0 if results else 1


def cmd_status(store: Store, args) -> int:
    paper = store.get(args.key)
    if paper is None:
        print(f"no such paper: {args.key}", file=sys.stderr)
        return 1
    paper.status = args.status
    store.save()
    print(f"{paper.key} -> {paper.status}")
    return 0


def cmd_export(store: Store, args) -> int:
    from .export import to_bibtex, to_csv, to_json, to_markdown

    papers = store.with_tag(args.tag) if args.tag else list(store)
    if args.format == "csv":
        text = to_csv(papers)
    elif args.format == "json":
        text = to_json(papers)
    elif args.format == "bibtex":
        text = to_bibtex(papers)
    else:
        text = to_markdown(papers, by_tag=args.by_tag)
    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
        print(f"wrote {len(papers)} paper(s) to {args.output}")
    else:
        print(text)
    return 0


def cmd_note(store: Store, args) -> int:
    import os
    import subprocess

    from .notes import ensure_note

    paper = store.get(args.key)
    if paper is None:
        print(f"no such paper: {args.key}", file=sys.stderr)
        return 1
    path = ensure_note(args.notes_dir, paper)
    editor = os.environ.get("EDITOR")
    if editor and not args.print_path:
        subprocess.call([editor, str(path)])
    else:
        print(path)
    return 0


def cmd_stats(store: Store, args) -> int:
    from .stats import format_summary, summarise

    print(format_summary(summarise(store)))
    return 0


def cmd_show(store: Store, args) -> int:
    paper = store.get(args.key)
    if paper is None:
        print(f"no such paper: {args.key}", file=sys.stderr)
        return 1
    print(paper.title)
    print(", ".join(paper.authors))
    print(f"{paper.venue or '-'} {paper.year or ''}".strip())
    print(f"status: {paper.status}   tags: {', '.join(paper.tags) or '-'}")
    if paper.doi:
        print(f"doi: {paper.doi}")
    if paper.abstract:
        print()
        print(paper.abstract)
    return 0


def cmd_remove(store: Store, args) -> int:
    if not store.remove(args.key):
        print(f"no such paper: {args.key}", file=sys.stderr)
        return 1
    store.save()
    print(f"removed {args.key}")
    return 0


def cmd_tags(store: Store, args) -> int:
    counts = store.all_tags()
    if not counts:
        print("no tags yet")
    for tag, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"{n:>4}  {tag}")
    return 0


def cmd_add_arxiv(store: Store, args) -> int:
    from .arxiv import fetch, parse_arxiv_id

    added = 0
    for raw in args.ids:
        arxiv_id = parse_arxiv_id(raw)
        paper = fetch(arxiv_id) if arxiv_id else None
        if paper is None:
            print(f"could not resolve: {raw}", file=sys.stderr)
            continue
        paper.tags = sorted(set(args.tag or []))
        if store.add(paper):
            added += 1
            print(f"added {paper.key}: {paper.title}")
        else:
            print(f"skip: {paper.key} already in library")
    store.save()
    return 0 if added else 1


def cmd_rename(store: Store, args) -> int:
    if not store.rename(args.old, args.new):
        print(f"cannot rename {args.old} -> {args.new}", file=sys.stderr)
        return 1
    store.save()
    print(f"renamed {args.old} -> {args.new}")
    return 0


def cmd_grep(store: Store, args) -> int:
    from .notes import search_notes

    hits = search_notes(args.notes_dir, " ".join(args.query))
    for path, n, line in hits:
        print(f"{path}:{n}: {line}")
    return 0 if hits else 1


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
    p.add_argument("-s", "--status", choices=STATUSES)
    p.add_argument("--sort", choices=("year", "key", "title", "added"), default="year")
    p.set_defaults(func=cmd_list)
    p = sub.add_parser("tag", help="add or remove tags")
    p.add_argument("key")
    p.add_argument("add", nargs="*")
    p.add_argument("-r", "--remove", action="append")
    p.set_defaults(func=cmd_tag)
    p = sub.add_parser("search", help="keyword search")
    p.add_argument("query", nargs="+")
    p.set_defaults(func=cmd_search)
    p = sub.add_parser("status", help="set reading status")
    p.add_argument("key")
    p.add_argument("status", choices=STATUSES)
    p.set_defaults(func=cmd_status)
    p = sub.add_parser("export", help="export the reading list")
    p.add_argument("-o", "--output", help="file to write (default: stdout)")
    p.add_argument("-t", "--tag", help="only papers with this tag")
    p.add_argument("--by-tag", action="store_true", help="group Markdown output by tag")
    p.add_argument("-f", "--format", choices=("markdown", "bibtex", "json", "csv"), default="markdown")
    p.set_defaults(func=cmd_export)
    p = sub.add_parser("note", help="create/open the note for a paper")
    p.add_argument("key")
    p.add_argument("--notes-dir", type=Path, default=Path("notes/papers"))
    p.add_argument("--print-path", action="store_true", help="print the path instead of opening $EDITOR")
    p.set_defaults(func=cmd_note)
    p = sub.add_parser("stats", help="reading statistics")
    p.set_defaults(func=cmd_stats)
    p = sub.add_parser("show", help="show details for one paper")
    p.add_argument("key")
    p.set_defaults(func=cmd_show)
    p = sub.add_parser("remove", help="remove a paper from the library")
    p.add_argument("key")
    p.set_defaults(func=cmd_remove)
    p = sub.add_parser("tags", help="list all tags with counts")
    p.set_defaults(func=cmd_tags)
    p = sub.add_parser("add-arxiv", help="import papers by arXiv ID or URL")
    p.add_argument("ids", nargs="+")
    p.add_argument("-t", "--tag", action="append")
    p.set_defaults(func=cmd_add_arxiv)
    p = sub.add_parser("rename", help="change a paper's citation key")
    p.add_argument("old")
    p.add_argument("new")
    p.set_defaults(func=cmd_rename)
    p = sub.add_parser("grep", help="search inside your notes")
    p.add_argument("query", nargs="+")
    p.add_argument("--notes-dir", type=Path, default=Path("notes"))
    p.set_defaults(func=cmd_grep)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    store = Store(args.library)
    return args.func(store, args)


if __name__ == "__main__":
    sys.exit(main())
