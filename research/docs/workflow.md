# Research workflow

How I use this repository day to day.

1. **Collect** -- export BibTeX from Google Scholar / Zotero and append it to `references.bib`.
2. **Import** -- `make import` loads new entries into the local library (duplicates are skipped).
3. **Triage** -- tag papers (`papertrail tag <key> nlp llm`) and mark the ones I am reading.
4. **Read & note** -- `papertrail note <key>` creates `notes/papers/<key>.md` from a template.
   Each note has a summary, key ideas and open questions.
5. **Synthesise** -- when a cluster of papers is done, write a comparison in `notes/topics/`.
6. **Reflect** -- every week I write a short entry in `log/` covering what I read, what I built
   and what is next.

## Conventions

- Citation keys are `surnameYEARfirstword` (e.g. `vaswani2017attention`).
- Tags are lowercase, hyphenated, and few: `nlp`, `vision`, `llm`, `alignment`, `efficiency`, ...
- Notes should be readable in a minute; detail goes in follow-up questions, not in the summary.
