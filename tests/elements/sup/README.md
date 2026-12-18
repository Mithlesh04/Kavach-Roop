# roop.sup

`sup(children: [Node] = [], …)` is a superscript, as HTML's `<sup>`: inline, `vertical-align: super`, `font-size: smaller`. Its ARIA 1.2 role, `superscript`, is checked by the web oracle ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The inline elements share their tables, at the top of the group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-phrasing.cases.toml](../basic-phrasing.cases.toml) | basic | positive, row `sup` | 10³ on one line |
| n/a | forms | | one form, the call |
| [defaults-phrasing.cases.toml](../defaults-phrasing.cases.toml) | defaults | positive, row `sup-align` | `vertical-align: super` |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | font, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | a smaller font, raised, makes the line taller: the oracle checks it in defaults |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `sup` | `on_click` |
| [defaults.matrix.toml](../defaults.matrix.toml) | a11y | web, matrix | its role, from the oracle |
| n/a | inputs, places | | as every element: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in its text shows as written |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `sup` | a `String` in `children` |
| [recipes-footnote](recipes-footnote.kav) | recipes | positive | a footnote mark on a price |
| n/a | stages | | nothing differs between stages |
