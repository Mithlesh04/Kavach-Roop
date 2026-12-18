# css.selector.universal

`*` matches every element, with no weight of its own ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). It still beats the elements' default styles, which are a weaker layer ([2.4](../../../docs/api/02-styles.md#24-which-declaration-wins)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-reset-margins](basic-reset-margins.kav) | basic | positive | `* { margin: 0 }` removes the default margins of `h1` and `p` |
| [values-selectors.cases.toml](../values-selectors.cases.toml) | values | web oracle | `*` against one tree |
| [values-order.matrix.toml](../specificity/values-order.matrix.toml) | values | positive | `*` loses to `button` in either order |
