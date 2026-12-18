# roop.kbd

`kbd(children: [Node] = [], …)` is a key or keys to press, as HTML's `<kbd>`: inline, in a monospace font (Ahem in a test app, [API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)). HTML-AAM gives it no role; how it shows is checked by the web oracle. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The inline elements share their tables, at the top of the group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-phrasing.cases.toml](../basic-phrasing.cases.toml) | basic | positive, row `kbd` | inside a sentence |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | font, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | monospace sizing: the oracle checks its box in defaults |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `kbd` | `on_click` |
| [defaults.matrix.toml](../defaults.matrix.toml) | a11y | web, matrix | from the oracle |
| n/a | inputs, places | | as every element: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in its text shows as written |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `kbd` | a `String` in `children` |
| [recipes-shortcut-hint](recipes-shortcut-hint.kav) | recipes | positive | a shortcut built from a list of keys |
| n/a | stages | | nothing differs between stages |
