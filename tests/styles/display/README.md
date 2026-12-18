# css.display

`display` sets the kind of box an element makes: `block`, `inline`, `inline-block`, `flex`, `inline-flex`, `grid`, `inline-grid`, `none`, `contents` or `list-item` ([API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). It doesn't inherit. Flex and grid items and absolutely positioned boxes compute to a block-level value, as CSS Display says. Its plain values, initial value and refused values are in the group's matrices ([styles/](../README.md)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-flex-row](basic-flex-row.kav) | basic | positive | two spans side by side in a flex row |
| [basic-none-takes-no-space](basic-none-takes-no-space.kav) | basic | positive | a `display: none` box is left out and the next moves up |
| [misuse-misspelled-flex](misuse-misspelled-flex.kav) | misuse | negative | `display: flexbox` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 14 rows | blockified items, `contents`, `none`, written twice, upper case |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | own display × parent display × position, pairwise |
