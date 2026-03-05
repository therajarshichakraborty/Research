# `papertrail search`

Keyword search over titles, authors, venues and abstracts.

```bash
papertrail search WORD [WORD ...]
```

## Examples

```bash
papertrail search residual learning
papertrail search hinton
```

All words must match (case-insensitive). Exit code is 1 when nothing matches.
