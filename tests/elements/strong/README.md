# roop.strong

`strong(children: [Node] = [], …)` marks text that matters, as HTML's `<strong>`: inline, `font-weight: bolder`. Its ARIA 1.2 role, `strong`, is checked by the web oracle ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The inline elements share their tables, at the top of the group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-phrasing.cases.toml](../basic-phrasing.cases.toml) | basic | positive, row `strong` | inside a sentence |
| n/a | forms | | one form, the call |
| [defaults-phrasing.cases.toml](../defaults-phrasing.cases.toml) | defaults | positive, row `strong-weight` | 700 |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | synthetic bold: the oracle checks its box in defaults |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `strong` | `on_click` |
| [defaults.matrix.toml](../defaults.matrix.toml) | a11y | web, matrix | its role, from the oracle |
| n/a | inputs, places | | as every element: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in its text shows as written |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `strong` | a `String` in `children` |
| [recipes-stock-note](../p/recipes-stock-note.kav) | recipes | positive | a strong count in a sentence, in the p folder |
| n/a | stages | | nothing differs between stages |
