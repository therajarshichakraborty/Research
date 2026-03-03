"""JSON-backed storage for the paper library."""
from __future__ import annotations

import json
import os
from datetime import date
from pathlib import Path

from .models import Paper

DEFAULT_PATH = Path(os.environ.get("PAPERTRAIL_LIBRARY", Path.home() / ".papertrail" / "library.json"))


class Store:
    def __init__(self, path: Path | str = DEFAULT_PATH):
        self.path = Path(path)
        self.papers: dict[str, Paper] = {}
        if self.path.exists():
            self.load()

    def load(self) -> None:
        data = json.loads(self.path.read_text(encoding="utf-8"))
        self.papers = {d["key"]: Paper.from_dict(d) for d in data.get("papers", [])}

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"version": 1, "papers": [p.to_dict() for p in self.papers.values()]}
        tmp = self.path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        os.replace(tmp, self.path)

    def add(self, paper: Paper) -> bool:
        """Add a paper; return False if it is already in the library."""
        if paper.key in self.papers or self.find_duplicate(paper):
            return False
        if not paper.added:
            paper.added = date.today().isoformat()
        self.papers[paper.key] = paper
        return True

    def get(self, key: str) -> Paper | None:
        return self.papers.get(key)

    def remove(self, key: str) -> bool:
        return self.papers.pop(key, None) is not None

    def __len__(self) -> int:
        return len(self.papers)

    def __iter__(self):
        return iter(sorted(self.papers.values(), key=lambda p: (p.year or 0, p.key)))

    def search(self, query: str) -> list[Paper]:
        terms = query.lower().split()
        results = []
        for paper in self:
            haystack = " ".join(
                [paper.title, " ".join(paper.authors), paper.abstract, paper.venue]
            ).lower()
            if all(t in haystack for t in terms):
                results.append(paper)
        return results

    def with_tag(self, tag: str) -> list[Paper]:
        return [p for p in self if tag in p.tags]

    def all_tags(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for paper in self:
            for tag in paper.tags:
                counts[tag] = counts.get(tag, 0) + 1
        return dict(sorted(counts.items()))

    def find_duplicate(self, paper: Paper) -> Paper | None:
        """Return an existing paper with the same DOI or normalised title."""
        norm = _normalise(paper.title)
        for existing in self.papers.values():
            if paper.doi and existing.doi and paper.doi.lower() == existing.doi.lower():
                return existing
            if norm and _normalise(existing.title) == norm:
                return existing
        return None

    def rename(self, old: str, new: str) -> bool:
        """Change a citation key; fails if ``old`` is missing or ``new`` is already taken."""
        if old not in self.papers or new in self.papers:
            return False
        paper = self.papers.pop(old)
        paper.key = new
        self.papers[new] = paper
        return True


def _normalise(title: str) -> str:
    return "".join(ch for ch in title.lower() if ch.isalnum())
