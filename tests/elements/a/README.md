# roop.a

`a(href: String = "", children: [Node] = [], …)` is a link, as HTML's `<a href>`: inline, underlined and blue by HTML's default style. With an `href` it is a `link` named by its text and is in the Tab order; without one it is generic ([API 8.1](../../../docs/api/08-accessibility.md#81-roles), [5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard)). Activating it calls the app's `on_link` with the href; the framework never opens a browser ([6.1](../../../docs/api/06-app-and-desktop.md#61-opening-the-app)). Other attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-link](basic-link.kav) | basic | positive | a click hands the href to the app |
| [basic-phrasing.cases.toml](../basic-phrasing.cases.toml) | basic | positive, row `a` | inside a sentence |
| n/a | forms | | one form, the call |
| [defaults-phrasing.cases.toml](../defaults-phrasing.cases.toml) | defaults | positive, 2 rows | link colour and underline |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | with no href: box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-phrasing.cases.toml](../layout-phrasing.cases.toml) | layout | positive, row `a` | as wide as its text |
| [events-keys.cases.toml](events-keys.cases.toml) | events | positive, 3 rows | Enter follows it; Space and letters don't |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `a` | `on_click` with no href |
| [a11y-href.cases.toml](a11y-href.cases.toml) | a11y | positive, 3 rows | link or not; the text wins over `title` |
| [a11y-label.cases.toml](../a11y-label.cases.toml) | a11y | positive, row `a` | `label` wins over the text |
| n/a | inputs, places, edges | | as every element: [div](../div/README.md) |
| [misuse-to](misuse-to.kav) | misuse | negative | a router's `to` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `a` | a `String` in `children` |
| [recipes-breadcrumbs](recipes-breadcrumbs.kav) | recipes | positive | breadcrumbs with the app's `on_link` |
| [recipes-menu-from-data](../nav/recipes-menu-from-data.kav) | recipes | positive | links from data, in the nav folder |
| n/a | stages | | nothing differs between stages |
