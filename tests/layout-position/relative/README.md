# roop.behaviour.position-relative

`position: relative` lays a box out in normal flow, then moves it by `top`, `left`, `bottom` and `right` (or `inset`) without moving anything else. When `top` and `bottom` are both set, `top` wins; for `left` and `right`, the start side wins (CSS Position 3 section 3.4, CSS 2 section 9.4.3; [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). A relative box is also the containing block of absolute boxes inside it: [absolute](../absolute/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-offset-keeps-space](basic-offset-keeps-space.kav) | basic | positive | the moved box's neighbours stay put |
| [layout-insets.cases.toml](layout-insets.cases.toml) | layout | positive, 9 rows | each side, both sides, %, negative, `inset`, auto |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | parent kinds (block, flex, grid) × four offsets, pairwise |
| n/a | misuse | | bad values are in `styles/position/` and `styles/top/` |
