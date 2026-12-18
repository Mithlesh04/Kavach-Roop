# roop.i

`i(children: [Node] = [], …)` is text in another voice (a word from another language, a term), as HTML's `<i>`: inline, italic, generic in the accessibility tree ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). For stress, use `em`. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The inline elements share their tables, at the top of the group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-phrasing.cases.toml](../basic-phrasing.cases.toml) | basic | positive, row `i` | inside a sentence |
| n/a | forms | | one form, the call |
| [defaults-phrasing.cases.toml](../defaults-phrasing.cases.toml) | defaults | positive, row `i-style` | italic |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-phrasing.cases.toml](../layout-phrasing.cases.toml) | layout | positive, row `i` | as wide as its text |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `i` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `i` | generic, left out |
| n/a | inputs, places | | as every element: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in its text shows as written |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `i` | a `String` in `children` |
| [recipes-local-name](recipes-local-name.kav) | recipes | positive | a dish's local name in italics |
| n/a | stages | | nothing differs between stages |
