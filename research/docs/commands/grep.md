# `papertrail grep`

Case-insensitive full-text search over every Markdown file in the notes folder.

```bash
papertrail grep induction heads
papertrail grep --notes-dir notes/topics "kv cache"
```

Prints `path:line: text` for every match; exit code 1 when nothing is found.
