"""A small, dependency-free BibTeX reader/writer."""
from __future__ import annotations

import re

_ENTRY_START = re.compile(r"@(\w+)\s*\{\s*([^,\s]*)\s*,", re.MULTILINE)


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
        end = _find_entry_end(text, match.end())
        entries.append({
            "type": match.group(1).lower(),
            "key": match.group(2),
            "body": text[match.end(): end - 1],
        })
    return entries
