# roop.ul

`ul(children: [Node] = [], …)` is a list whose order doesn't matter, as HTML's `<ul>`: a block with HTML's margins and 40 px left padding, holding `li` children with bullets. Its role is `list` ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). A list from data is `names.map(...)` ([1.4](../../../docs/api/01-elements.md#14-children)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-from-names](basic-from-names.kav) | basic | positive | one li per name, with `map` |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-markers.cases.toml](../ol/layout-markers.cases.toml) | layout | web, row `ul` | padding, margins and bullets |
| n/a | events | | `on_click` on a list is as on any container: [events-click.cases.toml](../events-click.cases.toml) covers `li` |
| [a11y-list](a11y-list.kav) | a11y | positive | `list` and `listitem` |
| n/a | inputs, places | | children work as for every container: [div](../div/README.md) |
| n/a | edges | | an empty list is an empty container ([div edges](../div/edges.cases.toml)) |
| [misuse-strings-as-items](misuse-strings-as-items.kav) | misuse | negative | a `[String]` as children |
| [recipes-cart-remove](recipes-cart-remove.kav) | recipes | positive | a cart whose rows can be removed |
| n/a | stages | | nothing differs between stages |
