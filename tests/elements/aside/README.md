# roop.aside

`aside(children: [Node] = [], …)` holds content beside the main text (a tip, related links), as HTML's `<aside>`: a block whose role is the `complementary` landmark ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-tip](basic-tip.kav) | basic | positive | an aside after a paragraph |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `aside` | two asides stack |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `aside` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `aside` | the `complementary` landmark |
| [a11y-label.cases.toml](../a11y-label.cases.toml) | a11y | positive, row `aside` | named by `label` |
| n/a | inputs, places, edges | | children work as for every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `aside` | a `String` in `children` |
| [recipes-page-landmarks](../main/recipes-page-landmarks.kav) | recipes | positive | an aside in a whole page, in the `main` folder |
| n/a | stages | | nothing differs between stages |
