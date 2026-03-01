"""Look up papers on arXiv by ID."""
from __future__ import annotations

import re

_ID = re.compile(r"(\d{4}\.\d{4,5})(v\d+)?|([a-z\-]+(?:\.[A-Z]{2})?/\d{7})(v\d+)?")


def parse_arxiv_id(text: str) -> str | None:
    """Extract a bare arXiv ID (version dropped) from an ID, abs/pdf URL or ``arXiv:`` string."""
    m = _ID.search(text.strip())
    if not m:
        return None
    return m.group(1) or m.group(3)
