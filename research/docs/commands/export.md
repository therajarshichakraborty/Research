# `papertrail export`

Export the library as Markdown or BibTeX.

```bash
papertrail export [-o FILE] [-t TAG] [--by-tag] [-f FORMAT]
```

## Examples

```bash
papertrail export --by-tag -o reading-list.md
papertrail export -t alignment -f bibtex > alignment.bib
```

Markdown output uses checkboxes for reading status.
