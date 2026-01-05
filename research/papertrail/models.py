"""Core data model for papertrail."""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field


@dataclass
class Paper:
    title: str
    authors: list[str]
    year: int | None = None
    venue: str = ""
    doi: str = ""
    url: str = ""
    abstract: str = ""
    tags: list[str] = field(default_factory=list)
    key: str = ""
