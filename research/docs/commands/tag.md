# `papertrail tag`

Add or remove tags on a paper.

```bash
papertrail tag KEY [TAG ...] [-r TAG]
```

## Examples

```bash
papertrail tag vaswani2017attention transformers attention
papertrail tag he2016deep -r to-skim
```

Tags are stored sorted and de-duplicated.
