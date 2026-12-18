# roop.code

`code(children: [Node] = [], …)` is a piece of code or a machine-made name, as HTML's `<code>`: inline, in a monospace font (Ahem in a test app, [API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)). Its ARIA 1.2 role, `code`, is checked by the web oracle. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The inline elements share their tables, at the top of the group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-phrasing.cases.toml](../basic-phrasing.cases.toml) | basic | positive, row `code` | inside a sentence |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | font, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | a browser may size a monospace font differently: the oracle checks its box in defaults |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `code` | `on_click` |
| [defaults.matrix.toml](../defaults.matrix.toml) | a11y | web, matrix | its role, from the oracle |
| n/a | inputs, places | | as every element: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in its text shows as written |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `code` | a `String` in `children` |
| [recipes-order-code](recipes-order-code.kav) | recipes | positive | an order code made from a number |
| n/a | stages | | nothing differs between stages |
