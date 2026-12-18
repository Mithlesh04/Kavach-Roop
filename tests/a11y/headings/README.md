# roop.behaviour.heading-levels

`h1` to `h6` are headings of levels 1 to 6, named by their text, which stays their child (a heading's children are not presentational), and `app.a11y()` writes `level=N` after the name and states ([API 8.1](../../../docs/api/08-accessibility.md#81-roles), [API 9.3](../../../docs/api/09-testing.md#93-dumps)).

| Case | Category | Check | About |
|---|---|---|---|
| [a11y-levels.cases.toml](a11y-levels.cases.toml) | a11y | positive, 6 rows | each heading element and its level |
| [a11y-outline](a11y-outline.kav) | a11y | positive | a page's headings and a paragraph, in tree order |
