# roop.mark

`mark(children: [Node] = [], …)` is text highlighted for the reader, such as a search match, as HTML's `<mark>`: inline, black on yellow. Its role, `mark`, is checked by the web oracle ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The inline elements share their tables, at the top of the group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-phrasing.cases.toml](../basic-phrasing.cases.toml) | basic | positive, row `mark` | inside a sentence |
| n/a | forms | | one form, the call |
| [defaults-phrasing.cases.toml](../defaults-phrasing.cases.toml) | defaults | positive, 2 rows | yellow background, black text |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-phrasing.cases.toml](../layout-phrasing.cases.toml) | layout | positive, row `mark` | as wide as its text |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `mark` | `on_click` |
| [defaults.matrix.toml](../defaults.matrix.toml) | a11y | web, matrix | its role, from the oracle |
| n/a | inputs, places | | as every element: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in its text shows as written |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `mark` | a `String` in `children` |
| [recipes-search-highlight](recipes-search-highlight.kav) | recipes | positive | search matches marked in results |
| n/a | stages | | nothing differs between stages |
