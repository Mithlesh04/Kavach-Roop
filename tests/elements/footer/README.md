# roop.footer

`footer(children: [Node] = [], …)` holds a page's or a part's closing notes, as HTML's `<footer>`: a block. Outside an article, aside, main, nav or section it is the `contentinfo` landmark (HTML-AAM, [API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-contentinfo](basic-contentinfo.kav) | basic | positive | the page's footer is contentinfo |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `footer` | two footers stack |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `footer` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `footer` | the `contentinfo` landmark |
| n/a | inputs, places, edges | | children work as for every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `footer` | a `String` in `children` |
| [recipes-page-landmarks](../main/recipes-page-landmarks.kav) | recipes | positive | a footer in a whole page, in the `main` folder |
| n/a | stages | | nothing differs between stages |
