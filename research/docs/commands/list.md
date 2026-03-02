# `papertrail list`

List papers, sorted by year.

```bash
papertrail list [-t TAG] [-s STATUS] [--sort FIELD]
```

## Examples

```bash
papertrail list
papertrail list -t vision
papertrail list -s reading --sort title
```

The first column shows the status: `[ ]` to-read, `[~]` reading, `[x]` done.
