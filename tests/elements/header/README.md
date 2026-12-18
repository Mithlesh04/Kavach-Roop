# roop.header

`header(children: [Node] = [], …)` holds a page's or a part's introduction, as HTML's `<header>`: a block. Outside an article, aside, main, nav or section it is the `banner` landmark (HTML-AAM, [API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-banner](basic-banner.kav) | basic | positive | the page's header is the banner |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `header` | two headers stack |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `header` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `header` | the `banner` landmark |
| n/a | a11y | | a header inside an article: HTML-AAM's newer mapping (`sectionheader`) is not settled in browsers, so the case waits |
| n/a | inputs, places, edges | | children work as for every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `header` | a `String` in `children` |
| [recipes-page-landmarks](../main/recipes-page-landmarks.kav) | recipes | positive | a header in a whole page, in the `main` folder |
| n/a | stages | | nothing differs between stages |
