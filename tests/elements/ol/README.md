# roop.ol

`ol(children: [Node] = [], …)` is a list whose order matters, as HTML's `<ol>`: a block like `ul`, numbering its `li` children. Its role is `list` ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes); HTML's `start` and `reversed` wait for the catalog.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-steps](basic-steps.kav) | basic | positive | three steps in order |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-markers.cases.toml](layout-markers.cases.toml) | layout | web, 2 rows | `ul` and `ol`: padding, margins, markers |
| n/a | events | | as any container: [events-click.cases.toml](../events-click.cases.toml) |
| [recipes-ranked-teas](recipes-ranked-teas.kav) | a11y | positive | a named `list` of `listitem`s |
| n/a | inputs, places, edges | | as `ul` and [div](../div/README.md) |
| [misuse-ordered-flag](misuse-ordered-flag.kav) | misuse | negative | `ul(ordered: true)` instead of `ol` |
| [recipes-ranked-teas](recipes-ranked-teas.kav) | recipes | positive | teas sorted by votes |
| n/a | stages | | nothing differs between stages |
