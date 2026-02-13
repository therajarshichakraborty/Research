# Changelog

## [Unreleased]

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
