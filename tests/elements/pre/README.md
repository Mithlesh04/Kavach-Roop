# roop.pre

`pre(children: [Node] = [], …)` is text shown as written, as HTML's `<pre>`: a block with margins of 1em, a monospace font and `white-space: pre`, so spaces and line breaks stay. In a test app every font family is Ahem ([API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)). Its role is generic. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-keeps-spaces](basic-keeps-spaces.kav) | basic | positive | runs of spaces and a line break stay |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | its box, margins and font come from the oracle in defaults |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `pre` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `pre` | generic, left out |
| n/a | inputs, places | | as every container: [div](../div/README.md) |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | markup in its text shows as written |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `pre` | a `String` in `children` |
| [recipes-receipt](recipes-receipt.kav) | recipes | positive | receipt lines joined with line breaks |
| n/a | stages | | nothing differs between stages |
