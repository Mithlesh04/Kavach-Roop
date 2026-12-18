# css.calc

`calc()` works a value out of other values: `+`, `-`, `*` and `/`, brackets, and any mix of units a property takes, `%` included ([API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). `+` and `-` need a space on each side. A result outside what the property allows is clamped where it is used, so a negative width is 0. `min()`, `max()` are in the group's [min-max.cases.toml](../min-max.cases.toml), and `clamp()` in [clamp/](../clamp/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-full-width-minus-sidebar](basic-full-width-minus-sidebar.kav) | basic | positive | content beside a 120px sidebar takes `calc(100% - 120px)` |
| [misuse-minus-without-spaces](misuse-minus-without-spaces.kav) | misuse | negative | `calc(100%-120px)` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 10 rows | percent and px, em, `*`, `/`, brackets, rem and vw, zero, negative, nested |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | property × expression × font size × parent's layout, pairwise |
