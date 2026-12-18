# roop.li

`li(children: [Node] = [], …)` is one item of a `ul` or `ol`, as HTML's `<li>`: `display: list-item`, with a marker. Its role is `listitem`, and its text stays its child in the accessibility tree ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Items from data are told apart by `id` ([4.6](../../../docs/api/04-state-and-hooks.md#46-lists-and-keys)), never by `key:`, which only a hook's call takes. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes); HTML's `value` waits for the catalog.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-item](basic-item.kav) | basic | positive | an item with a text and a span |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-markers.cases.toml](../ol/layout-markers.cases.toml) | layout | web, 2 rows | items in a ul and an ol |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `li` | `on_click` |
| [a11y-list](../ul/a11y-list.kav) | a11y | positive | `listitem`, in the ul folder |
| n/a | inputs, places, edges | | as every container: [div](../div/README.md) |
| [misuse-key-on-item](misuse-key-on-item.kav) | misuse | negative | `key:` on an li |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `li` | a `String` in `children` |
| [recipes-cart-remove](../ul/recipes-cart-remove.kav) | recipes | positive | items with remove buttons, in the ul folder |
| n/a | stages | | nothing differs between stages |
