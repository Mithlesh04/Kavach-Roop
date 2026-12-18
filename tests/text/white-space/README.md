# roop.behaviour.white-space

`white-space` decides whether runs of spaces collapse, whether line breaks in the text are kept, and whether lines wrap: `normal` collapses both and wraps, `nowrap` collapses and doesn't wrap, `pre` keeps both and doesn't wrap, `pre-wrap` and `break-spaces` keep both and wrap, `pre-line` keeps line breaks only (CSS Text 3 section 3; [API 1.2, 3.3](../../../docs/api/01-elements.md#12-text)). Line breaks in a Kavach string are written in a backtick template, `` `rain\nfalls` ``.

`app.text()` is `innerText`: it keeps preserved spaces and line breaks but not wraps, so the wide table reads it and the narrow one reads `app.layout()` from the web oracle. Where `pre-wrap` and `break-spaces` wrap, spaces at a line's end hang or take room; those are in the web matrix ([API 9.3](../../../docs/api/09-testing.md#93-dumps)).

| Case | Category | Check | About |
|---|---|---|---|
| [layout-lines.cases.toml](layout-lines.cases.toml) | layout | positive, 6 rows | each mode with two spaces and a line break |
| [layout-lines-narrow.cases.toml](layout-lines-narrow.cases.toml) | layout | positive, 4 rows, web | which modes wrap in a 48px box |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | mode × width × spaces, tabs and line breaks, full |
| n/a | misuse | | bad values are in `styles/white-space/` |
