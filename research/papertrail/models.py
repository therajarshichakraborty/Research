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
    status: str = "to-read"
    added: str = ""

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Paper":
        known = set(cls.__dataclass_fields__)
        return cls(**{k: v for k, v in data.items() if k in known})

    def __post_init__(self) -> None:
        if not self.key:
            self.key = make_key(self.authors, self.year, self.title)
        self.doi = normalise_doi(self.doi)
        if self.status not in STATUSES:
            raise ValueError(f"unknown status: {self.status!r}")


STATUSES = ("to-read", "reading", "done")

_STOPWORDS = {"a", "an", "the", "on", "of", "for", "and", "in", "to", "is", "are"}


def make_key(authors: list[str], year: int | None, title: str) -> str:
    """Build a citation key like ``vaswani2017attention``."""
    surname = "anon"
    if authors:
        first = authors[0].strip()
        if "," in first:
            surname = first.split(",")[0]
        elif first.split():
            surname = first.split()[-1]
    surname = re.sub(r"[^a-z]", "", surname.lower()) or "anon"
    words = [w for w in re.findall(r"[a-z0-9]+", title.lower()) if w not in _STOPWORDS]
    word = words[0] if words else "untitled"
    return f"{surname}{year or ''}{word}"


def normalise_doi(doi: str) -> str:
    """Strip resolver prefixes so DOIs compare equal: ``https://doi.org/10.x`` -> ``10.x``."""
    doi = doi.strip()
    for prefix in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "doi:"):
        if doi.lower().startswith(prefix):
            doi = doi[len(prefix):]
    return doi.lower()
