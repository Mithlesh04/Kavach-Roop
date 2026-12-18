# roop.b

`b(children: [Node] = [], …)` draws text bold with no extra meaning, as HTML's `<b>`: inline, `font-weight: bolder`, generic in the accessibility tree ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). For text that matters, use `strong`. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The inline elements share their tables, at the top of the group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-phrasing.cases.toml](../basic-phrasing.cases.toml) | basic | positive, row `b` | inside a sentence |
| n/a | forms | | one form, the call |
| [defaults-phrasing.cases.toml](../defaults-phrasing.cases.toml) | defaults | positive, row `b-weight` | 700 |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | browsers differ in how a synthetic bold widens Ahem's glyphs: the oracle checks its box in defaults |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `b` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `b` | generic, left out |
| n/a | inputs, places | | as every element: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in its text shows as written |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `b` | a `String` in `children` |
| [recipes-dish-names](recipes-dish-names.kav) | recipes | positive | bold dish names from data |
| n/a | stages | | nothing differs between stages |
