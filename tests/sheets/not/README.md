# css.selector.not

`:not(simple)` matches what its one simple selector doesn't; its weight is its argument's ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), specificity in Selectors 4). A list or a complex selector inside it is refused: [refused-selectors/](../refused-selectors/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-open-items](basic-open-items.kav) | basic | positive | items without `done` are bold |
| [values-selectors.cases.toml](../values-selectors.cases.toml) | values | web oracle | `.item:not(.done)` and `li:not(#tea)` against one tree |
| [values-order.matrix.toml](../specificity/values-order.matrix.toml) | values | positive | `button:not(.ghost)` weighs as a class and an element |
