"""Look up papers on arXiv by ID."""
from __future__ import annotations

import re

from .models import Paper

_ID = re.compile(r"(\d{4}\.\d{4,5})(v\d+)?|([a-z\-]+(?:\.[A-Z]{2})?/\d{7})(v\d+)?")


def parse_arxiv_id(text: str) -> str | None:
    """Extract a bare arXiv ID (version dropped) from an ID, abs/pdf URL or ``arXiv:`` string."""
    m = _ID.search(text.strip())
    if not m:
        return None
    return m.group(1) or m.group(3)


ATOM = "{http://www.w3.org/2005/Atom}"
API = "http://export.arxiv.org/api/query?id_list={}"


def parse_atom(xml_text: str) -> Paper | None:
    """Turn an arXiv API Atom response into a Paper (first entry only)."""
    import xml.etree.ElementTree as ET

    entry = ET.fromstring(xml_text).find(f"{ATOM}entry")
    if entry is None or entry.find(f"{ATOM}title") is None:
        return None

    def text(tag: str) -> str:
        return " ".join((entry.findtext(f"{ATOM}{tag}") or "").split())

    arxiv_id = parse_arxiv_id(text("id")) or ""
    year = text("published")[:4]
    return Paper(
        title=text("title"),
        authors=[" ".join((a.findtext(f"{ATOM}name") or "").split()) for a in entry.findall(f"{ATOM}author")],
        year=int(year) if year.isdigit() else None,
        venue=f"arXiv preprint arXiv:{arxiv_id}",
        url=f"https://arxiv.org/abs/{arxiv_id}",
        abstract=text("summary"),
    )


def fetch(arxiv_id: str, timeout: float = 10.0) -> Paper | None:
    from urllib.request import urlopen

    with urlopen(API.format(arxiv_id), timeout=timeout) as resp:
        return parse_atom(resp.read().decode("utf-8"))
