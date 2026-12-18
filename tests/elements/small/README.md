# roop.small

`small(children: [Node] = [], …)` is side comment or small print, as HTML's `<small>`: inline, `font-size: smaller`, generic in the accessibility tree ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The inline elements share their tables, at the top of the group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-phrasing.cases.toml](../basic-phrasing.cases.toml) | basic | positive, row `small` | inside a sentence |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | its smaller font, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | `smaller` is a fractional size: the oracle checks its box in defaults |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `small` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `small` | generic, left out |
| n/a | inputs, places | | as every element: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in its text shows as written |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `small` | a `String` in `children` |
| [recipes-footnote](../sup/recipes-footnote.kav) | recipes | positive | small print under a price, in the sup folder |
| [basic-contentinfo](../footer/basic-contentinfo.kav) | recipes | positive | small print in a footer |
| n/a | stages | | nothing differs between stages |
