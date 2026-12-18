# roop.blockquote

`blockquote(children: [Node] = [], …)` is a quotation from elsewhere, as HTML's `<blockquote>`: a block with margins of 1em above and below and 40px on each side. Its role is `blockquote` ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes); HTML's `cite` waits for the catalog.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-quote](basic-quote.kav) | basic | positive | a quoted paragraph |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box (its 40px sides) and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `blockquote` | with margins reset, two stack |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `blockquote` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `blockquote` | the role `blockquote` |
| n/a | inputs, places, edges | | as every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `blockquote` | a `String` in `children` |
| [recipes-testimonials](recipes-testimonials.kav) | recipes | positive | quotes from data; "Fresh samosas daily." just fits the 320px between the margins |
| n/a | stages | | nothing differs between stages |
