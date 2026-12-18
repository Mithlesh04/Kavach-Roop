# roop.h1

`h1(children: [Node] = [], …)` is the top heading, as HTML's `<h1>`: a bold block with a 2em font and margins of 0.67em. Its role is `heading` with level 1, named by its text ([API 8.1](../../../docs/api/08-accessibility.md#81-roles), [8.2](../../../docs/api/08-accessibility.md#82-names)). The six headings share their tables, at the top of the group. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-headings.cases.toml](../basic-headings.cases.toml) | basic | positive, row `h1` | a heading before a paragraph, in the tree dump |
| n/a | forms | | one form, the call |
| [defaults-headings.cases.toml](../defaults-headings.cases.toml) | defaults | positive, row `h1` | block, bold, 32px |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | box with its default margins, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-headings.cases.toml](../layout-headings.cases.toml) | layout | positive, row `h1` | 400 x 32 with margins reset |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `h1` | `on_click` |
| [a11y-headings.cases.toml](../a11y-headings.cases.toml) | a11y | positive, row `h1` | `heading` level 1 |
| n/a | inputs, places, edges | | as every container: [div](../div/README.md); markup in its text: [edges-text-not-markup](../edges-text-not-markup.matrix.toml) |
| [misuse-headings.cases.toml](../misuse-headings.cases.toml) | misuse | negative, row `h1` | `heading(level: 1)` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `h1` | a `String` in `children` |
| [recipes-menu-outline](recipes-menu-outline.kav) | recipes | positive | a page outline of h1, h2 and h3 |
| n/a | stages | | nothing differs between stages |
