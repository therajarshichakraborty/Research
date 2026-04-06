# Changelog

## [Unreleased]

## [0.3.0]

### Added
- `add-arxiv`: import papers by arXiv ID or URL.
- `tags`, `rename` and `grep` (full-text search in notes) commands.
- `list --status` and `list --sort`.
- JSON and CSV export formats.
- Longest reading streak in `stats`.
- `PAPERTRAIL_LIBRARY` environment variable.
- `py.typed` marker.

### Fixed
- DOIs are normalised (resolver prefixes stripped, lower-cased).
- LaTeX accents in BibTeX fields are decoded; `@misc` entries get a venue.

## [0.2.0]

### Added
- `note`, `stats`, `show` and `remove` commands.
- BibTeX export of filtered subsets (`export -f bibtex`).
- Duplicate detection on import (DOI or normalised title).
- Date-added tracking and monthly reading statistics.
- CI on Python 3.9, 3.11 and 3.12.

### Fixed
- `@comment`, `@preamble` and `@string` blocks are no longer parsed as entries.

## [0.1.0]

### Added
- BibTeX import (`papertrail add`) with nested-brace and quoted-value support.
- JSON library store with atomic writes.
- `list`, `tag`, `search`, `status` and `export` commands.
- Markdown reading-list export, optionally grouped by tag.
