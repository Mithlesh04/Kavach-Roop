# roop.nav

`nav(children: [Node] = [], …)` holds the main links of a page or a part, as HTML's `<nav>`: a block whose role is the `navigation` landmark ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-links](basic-links.kav) | basic | positive | a nav with two links |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `nav` | two navs stack |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `nav` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `nav` | the `navigation` landmark |
| [a11y-label.cases.toml](../a11y-label.cases.toml) | a11y | positive, row `nav` | named by `label` |
| n/a | inputs, places, edges | | children work as for every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `nav` | a `String` in `children` |
| [recipes-menu-from-data](recipes-menu-from-data.kav) | recipes | positive | links from data; a click reaches `on_link` |
| n/a | stages | | nothing differs between stages |
