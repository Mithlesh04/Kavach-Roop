# roop.behaviour.flex-align-self

`align-self` aligns one flex item across the line and overrides the container's `align-items`; `auto` takes the container's value. Only an item with an auto cross size stretches ([CSS Flexbox 1 section 8.3](https://www.w3.org/TR/css-flexbox-1/#align-items-property); [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-one-item-at-the-end](basic-one-item-at-the-end.kav) | basic | positive | one bar of a chart at the bottom |
| [layout-over-align-items.cases.toml](layout-over-align-items.cases.toml) | layout | positive, 6 rows | `align-self` against `align-items`, and `auto` |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | direction × wrap × align-items × align-self × the item's size and margins, pairwise |
| n/a | misuse | | bad values are in `styles/align-self/` |
