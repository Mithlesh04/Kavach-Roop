# roop.behaviour.flex-order

`order` places flex items by their order value, lowest first, and items with the same value in tree order ([CSS Flexbox 1 section 5.4](https://www.w3.org/TR/css-flexbox-1/#order-property)). It changes only where boxes go: `app.layout()` lists boxes in tree order ([API 9.3](../../../docs/api/09-testing.md#93-dumps)), and so do focus and the accessibility tree.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-dump-keeps-tree-order](basic-dump-keeps-tree-order.kav) | basic | positive | three steps placed by `order`, dumped in tree order |
| [layout.cases.toml](layout.cases.toml) | layout | positive, 6 rows | zero, negative, tied and reversed orders |
| n/a | misuse | | `order` takes integers only; bad values are in `styles/order/` |
