"""JSON-backed storage for the paper library."""
from __future__ import annotations

import json
from pathlib import Path

from .models import Paper

DEFAULT_PATH = Path.home() / ".papertrail" / "library.json"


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
        self.path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
