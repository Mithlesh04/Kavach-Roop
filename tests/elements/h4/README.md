# roop.h4

`h4(children: [Node] = [], …)` is a fourth-level heading, as HTML's `<h4>`: a bold block with a 1em font and margins of 1.33em. Its role is `heading` with level 4, named by its text ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). The six headings share their tables, at the top of the group. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-headings.cases.toml](../basic-headings.cases.toml) | basic | positive, row `h4` | a heading before a paragraph, in the tree dump |
| n/a | forms | | one form, the call |
| [defaults-headings.cases.toml](../defaults-headings.cases.toml) | defaults | positive, row `h4` | block, bold, 16px |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | box with its default margins, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-headings.cases.toml](../layout-headings.cases.toml) | layout | positive, row `h4` | 400 x 16 with margins reset |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `h4` | `on_click` |
| [a11y-headings.cases.toml](../a11y-headings.cases.toml) | a11y | positive, row `h4` | `heading` level 4 |
| n/a | inputs, places, edges | | as every container: [div](../div/README.md) |
| [misuse-headings.cases.toml](../misuse-headings.cases.toml) | misuse | negative, row `h4` | `heading(level: 4)` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `h4` | a `String` in `children` |
| n/a | recipes | | headings in a page are shown by [h1's outline](../h1/recipes-menu-outline.kav); h4 adds nothing new |
| n/a | stages | | nothing differs between stages |
