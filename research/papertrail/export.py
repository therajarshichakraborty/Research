"""Exporters: Markdown reading lists and BibTeX subsets."""
from __future__ import annotations

from typing import Iterable

from .models import Paper

_CHECK = {"to-read": "[ ]", "reading": "[~]", "done": "[x]"}


def _line(p: Paper) -> str:
    authors = ", ".join(p.authors[:3]) + (" et al." if len(p.authors) > 3 else "")
    link = f" -- [link]({p.url})" if p.url else (f" -- doi:{p.doi}" if p.doi else "")
    return f"- {_CHECK.get(p.status, '[ ]')} **{p.title}** ({p.year or 'n.d.'}). {authors}{link}"


def to_markdown(papers: Iterable[Paper], title: str = "Reading list", by_tag: bool = False) -> str:
    papers = list(papers)
    lines = [f"# {title}", ""]
    if by_tag:
        groups: dict[str, list[Paper]] = {}
        for p in papers:
            for tag in p.tags or ["untagged"]:
                groups.setdefault(tag, []).append(p)
        for tag in sorted(groups):
            lines += [f"## {tag}", ""] + [_line(p) for p in groups[tag]] + [""]
    else:
        lines += [_line(p) for p in papers]
    lines += ["", f"_{len(papers)} papers_", ""]
    return "\n".join(lines)


def to_bibtex(papers: Iterable[Paper]) -> str:
    from .bib import paper_to_bibtex

    return "\n\n".join(paper_to_bibtex(p) for p in papers) + "\n"


def to_json(papers: Iterable[Paper]) -> str:
    import json

    return json.dumps([p.to_dict() for p in papers], indent=2, ensure_ascii=False) + "\n"


def to_csv(papers: Iterable[Paper]) -> str:
    import csv
    import io

    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(["key", "title", "authors", "year", "venue", "status", "tags", "doi"])
    for p in papers:
        writer.writerow([p.key, p.title, "; ".join(p.authors), p.year or "", p.venue, p.status,
                         " ".join(p.tags), p.doi])
    return buf.getvalue()
