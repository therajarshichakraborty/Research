# `papertrail add-arxiv`

Import papers straight from arXiv by ID or URL (needs network access).

```bash
papertrail add-arxiv 1706.03762
papertrail add-arxiv https://arxiv.org/abs/2106.09685v2 arXiv:2305.14314 -t llm
```

Versions (`v2`) are ignored. Title, authors, year, abstract and the abs URL are filled in from the
arXiv API; duplicates already in the library are skipped.
