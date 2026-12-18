# roop.span

`span(children: [Node] = [], …)` marks part of a line with no meaning of its own, as HTML's `<span>`: inline, generic, left out of the accessibility tree ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). It is the inline wrapper for styles and handlers. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The inline elements share their tables, at the top of the group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-phrasing.cases.toml](../basic-phrasing.cases.toml) | basic | positive, row `span` | inside a sentence, on one line |
| n/a | forms | | one form, the call |
| [defaults-phrasing.cases.toml](../defaults-phrasing.cases.toml) | defaults | positive, row `span-display` | inline |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-phrasing.cases.toml](../layout-phrasing.cases.toml) | layout | positive, row `span` | as wide as its text |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `span` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `span` | generic, left out |
| n/a | inputs, places | | as every element: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in its text shows as written |
| [misuse-style-string](misuse-style-string.kav) | misuse | negative | CSS text as a plain `String` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `span` | a `String` in `children` |
| [recipes-stock-badge](recipes-stock-badge.kav) | recipes | positive | a badge coloured by a class |
| n/a | stages | | nothing differs between stages |
