"""Per-paper Markdown notes."""
from __future__ import annotations

from pathlib import Path

from .models import Paper

TEMPLATE = """# {title}

- **Authors:** {authors}
- **Year:** {year}
- **Venue:** {venue}
- **Key:** `{key}`

## Summary

## Key ideas

## Questions / follow-ups
"""


def note_path(notes_dir: Path, paper: Paper) -> Path:
    return Path(notes_dir) / f"{paper.key}.md"


def ensure_note(notes_dir: Path, paper: Paper) -> Path:
    """Create a note from the template if it does not exist yet."""
    path = note_path(notes_dir, paper)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(TEMPLATE.format(
            title=paper.title,
            authors=", ".join(paper.authors),
            year=paper.year or "n.d.",
            venue=paper.venue or "-",
            key=paper.key,
        ), encoding="utf-8")
    return path


def search_notes(notes_dir: Path, query: str) -> list[tuple[Path, int, str]]:
    """Case-insensitive search over all notes; returns (path, line number, line)."""
    hits = []
    needle = query.lower()
    for path in sorted(Path(notes_dir).rglob("*.md")):
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if needle in line.lower():
                hits.append((path, n, line.strip()))
    return hits
