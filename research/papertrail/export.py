"""Exporters: Markdown reading lists and BibTeX subsets."""
from __future__ import annotations

from typing import Iterable

from .models import Paper

_CHECK = {"to-read": "[ ]", "reading": "[~]", "done": "[x]"}


def _line(p: Paper) -> str:
    authors = ", ".join(p.authors[:3]) + (" et al." if len(p.authors) > 3 else "")
    link = f" -- [link]({p.url})" if p.url else (f" -- doi:{p.doi}" if p.doi else "")
    return f"- {_CHECK.get(p.status, '[ ]')} **{p.title}** ({p.year or 'n.d.'}). {authors}{link}"


def to_markdown(papers: Iterable[Paper], title: str = "Reading list") -> str:
    papers = list(papers)
    lines = [f"# {title}", ""]
    lines += [_line(p) for p in papers]
    lines += ["", f"_{len(papers)} papers_", ""]
    return "\n".join(lines)
