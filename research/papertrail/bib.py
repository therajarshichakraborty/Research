"""A small, dependency-free BibTeX reader/writer."""
from __future__ import annotations

import re

from .models import Paper

_ENTRY_START = re.compile(r"@(\w+)\s*\{\s*([^,\s]*)\s*,", re.MULTILINE)
_IGNORED = {"comment", "preamble", "string"}


def _find_entry_end(text: str, start: int) -> int:
    """Return the index just past the closing brace of an entry body."""
    depth = 1
    i = start
    while i < len(text) and depth:
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
        i += 1
    return i


def parse_entries(text: str) -> list[dict]:
    """Split BibTeX text into raw entries: ``{"type", "key", "body"}``."""
    entries = []
    for match in _ENTRY_START.finditer(text):
        if match.group(1).lower() in _IGNORED:
            continue
        end = _find_entry_end(text, match.end())
        entries.append({
            "type": match.group(1).lower(),
            "key": match.group(2),
            "body": text[match.end(): end - 1],
        })
    return entries


def _read_value(body: str, i: int) -> tuple[str, int]:
    """Read a field value starting at ``body[i]``; return (value, next_index)."""
    while i < len(body) and body[i].isspace():
        i += 1
    if i >= len(body):
        return "", i
    if body[i] == "{":
        depth, j = 1, i + 1
        while j < len(body) and depth:
            if body[j] == "{":
                depth += 1
            elif body[j] == "}":
                depth -= 1
            j += 1
        return body[i + 1: j - 1], j
    if body[i] == '"':
        j = body.find('"', i + 1)
        j = len(body) if j == -1 else j
        return body[i + 1: j], j + 1
    j = i
    while j < len(body) and body[j] not in ",\n":
        j += 1
    return body[i:j].strip(), j


_FIELD_NAME = re.compile(r"\s*,?\s*([A-Za-z_-]+)\s*=")


def parse_fields(body: str) -> dict[str, str]:
    """Parse ``name = value`` pairs from an entry body."""
    fields: dict[str, str] = {}
    i = 0
    while True:
        m = _FIELD_NAME.match(body, i)
        if not m:
            break
        value, i = _read_value(body, m.end())
        clean = _decode_latex(value).replace("{", "").replace("}", "")
        fields[m.group(1).lower()] = " ".join(clean.split())
    return fields


def _split_authors(raw: str) -> list[str]:
    return [a.strip() for a in re.split(r"\s+and\s+", raw) if a.strip()]


def entry_to_paper(entry: dict) -> Paper:
    f = parse_fields(entry["body"])
    year = f.get("year", "")
    return Paper(
        title=f.get("title", ""),
        authors=_split_authors(f.get("author", "")),
        year=int(year) if year.isdigit() else None,
        venue=f.get("journal") or f.get("booktitle") or f.get("howpublished") or f.get("publisher") or "",
        doi=f.get("doi", ""),
        url=f.get("url", ""),
        abstract=f.get("abstract", ""),
        key=entry["key"],
    )


def load_bibtex(text: str) -> list[Paper]:
    return [entry_to_paper(e) for e in parse_entries(text)]


def paper_to_bibtex(paper: Paper, entry_type: str = "article") -> str:
    lines = [f"@{entry_type}{{{paper.key},"]
    fields = [
        ("title", paper.title),
        ("author", " and ".join(paper.authors)),
        ("year", str(paper.year) if paper.year else ""),
        ("journal", paper.venue),
        ("doi", paper.doi),
        ("url", paper.url),
    ]
    for name, value in fields:
        if value:
            lines.append(f"  {name} = {{{value}}},")
    lines.append("}")
    return "\n".join(lines)


_ACCENTS = {
    '\\"': {"a": "ä", "o": "ö", "u": "ü", "e": "ë", "i": "ï", "A": "Ä", "O": "Ö", "U": "Ü"},
    "\\'": {"a": "á", "e": "é", "i": "í", "o": "ó", "u": "ú", "E": "É"},
    "\\`": {"a": "à", "e": "è", "o": "ò", "u": "ù"},
    "\\~": {"n": "ñ", "a": "ã", "o": "õ"},
    "\\^": {"a": "â", "e": "ê", "o": "ô", "i": "î", "u": "û"},
}
_ACCENT_RE = re.compile(r"\{?\\([\"'`~^])\{?([A-Za-z])\}?\}?")


def _decode_latex(value: str) -> str:
    """Turn common LaTeX accent macros such as {\\"o} and {\\'e} into Unicode characters."""
    def repl(m: re.Match) -> str:
        return _ACCENTS.get("\\" + m.group(1), {}).get(m.group(2), m.group(0))

    return _ACCENT_RE.sub(repl, value)
