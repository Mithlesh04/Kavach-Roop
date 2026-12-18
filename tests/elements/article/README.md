# roop.article

`article(children: [Node] = [], …)` is a piece that stands on its own (a post, a review, a product card), as HTML's `<article>`: a block whose role is `article` ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-review](basic-review.kav) | basic | positive | an article with a heading and a paragraph |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `article` | two articles stack |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `article` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `article` | the role `article` |
| [a11y-label.cases.toml](../a11y-label.cases.toml) | a11y | positive, row `article` | named by `label` |
| n/a | inputs, places, edges | | children work as for every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `article` | a `String` in `children` |
| [recipes-review-list](recipes-review-list.kav) | recipes | positive | one article per review, from data |
| n/a | stages | | nothing differs between stages |
