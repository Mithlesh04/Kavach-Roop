# roop.section

`section(children: [Node] = [], …)` is a part of a page with its own heading, as HTML's `<section>`: a block. With a name (`label`, [API 8.2](../../../docs/api/08-accessibility.md#82-names)) it is a `region` landmark; without one it is generic and left out of the accessibility tree ([8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-news](basic-news.kav) | basic | positive | a named section is a region with its heading and paragraph |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `section` | two sections stack |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `section` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `section` | no name: generic, left out |
| [a11y-label.cases.toml](../a11y-label.cases.toml) | a11y | positive, row `section` | a name makes it a region |
| n/a | inputs, places, edges | | children work as for every container: [div](../div/README.md) |
| [misuse-aria-label](misuse-aria-label.kav) | misuse | negative | `aria_label` instead of `label` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `section` | a `String` in `children` |
| [recipes-settings-page](recipes-settings-page.kav) | recipes | positive | a settings page made of sections |
| n/a | stages | | nothing differs between stages |
