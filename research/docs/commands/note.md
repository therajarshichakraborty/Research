# `papertrail note`

Create (from a template) and open the Markdown note for a paper.

```bash
papertrail note KEY [--notes-dir DIR] [--print-path]
```

## Examples

```bash
papertrail note ho2020denoising
papertrail note ho2020denoising --print-path
```

Opens `$EDITOR` if it is set; existing notes are never overwritten.
