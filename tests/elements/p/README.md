# roop.p

`p(children: [Node] = [], …)` is a paragraph, as HTML's `<p>`: a block with margins of 1em above and below, which collapse with its neighbours' as CSS says. Its role is `paragraph`, with no name; its text stays its child in the accessibility tree ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-two-paragraphs](basic-two-paragraphs.kav) | basic | positive | two paragraphs, one text line each |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `p` | with margins reset, two paragraphs stack |
| [layout-margins.cases.toml](layout-margins.cases.toml) | layout | web, 4 rows | default margins and their collapsing |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `p` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `p` | `paragraph` |
| n/a | inputs, places | | as every container: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in a text shows as written |
| [misuse-text-argument](misuse-text-argument.kav) | misuse | negative | `p(text: "…")` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `p` | a `String` in `children` |
| [recipes-stock-note](recipes-stock-note.kav) | recipes | positive | texts and a `strong` count on one line |
| n/a | stages | | nothing differs between stages |
