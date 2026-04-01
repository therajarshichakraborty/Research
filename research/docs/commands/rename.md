# `papertrail rename`

Change a paper's citation key.

```bash
papertrail rename OLD NEW
papertrail rename doe2020residual he2016deep
```

Fails (exit code 1) if `OLD` does not exist or `NEW` is already used. Rename the note file in
`notes/papers/` yourself if you already created one.
