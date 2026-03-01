# `papertrail add`

Import papers from one or more BibTeX files.

```bash
papertrail add FILE [FILE ...] [-t TAG]
```

## Examples

```bash
papertrail add references.bib
papertrail add new.bib -t llm -t to-skim
```

Entries already in the library (same key, DOI or normalised title) are skipped.
