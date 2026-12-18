# roop.main

`main(children: [Node] = [], …)` is the page's main content, as HTML's `<main>`: a block whose role is the `main` landmark ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). A program's entry is `fn main`, so the element is called through the package, `use roop` and `roop.main(...)`: bringing it in by name would declare `main` twice. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-qualified-call](basic-qualified-call.kav) | basic | positive | `roop.main` holding a paragraph |
| n/a | forms | | one form, `roop.main(...)`; see above |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `main` | two mains stack |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `main` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `main` | the `main` landmark |
| [a11y-label.cases.toml](../a11y-label.cases.toml) | a11y | positive, row `main` | named by `label` |
| n/a | inputs, places, edges | | children work as for every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `main` | a `String` in `children` |
| [misuse-brought-in-by-name](misuse-brought-in-by-name.kav) | misuse | negative | `use roop.{main}` beside `fn main` is `duplicate` (Kavach spec 1.15) |
| [recipes-page-landmarks](recipes-page-landmarks.kav) | recipes | positive | header, nav, main, aside and footer of one page |
| n/a | stages | | nothing differs between stages |
