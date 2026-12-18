# roop.h6

`h6(children: [Node] = [], …)` is a sixth-level heading, as HTML's `<h6>`: a bold block with a 0.67em font and margins of 2.33em. Its role is `heading` with level 6, named by its text ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). The six headings share their tables, at the top of the group. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-headings.cases.toml](../basic-headings.cases.toml) | basic | positive, row `h6` | a heading before a paragraph, in the tree dump |
| n/a | forms | | one form, the call |
| [defaults-headings.cases.toml](../defaults-headings.cases.toml) | defaults | positive, row `h6` | block, bold, 10.72px |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | its box, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | 10.72px is fractional: its box comes from the oracle in defaults |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `h6` | `on_click` |
| [a11y-headings.cases.toml](../a11y-headings.cases.toml) | a11y | positive, row `h6` | `heading` level 6 |
| n/a | inputs, places, edges | | as every container: [div](../div/README.md) |
| [misuse-headings.cases.toml](../misuse-headings.cases.toml) | misuse | negative, row `h6` | `heading(level: 6)` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `h6` | a `String` in `children` |
| n/a | recipes | | headings in a page are shown by [h1's outline](../h1/recipes-menu-outline.kav); h6 adds nothing new |
| n/a | stages | | nothing differs between stages |
