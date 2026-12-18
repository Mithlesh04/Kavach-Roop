# css.selector.child

A child selector, `.menu > .item`, matches an `.item` whose parent is a `.menu` ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). Sibling combinators (`+`, `~`) are refused: [refused-selectors/](../refused-selectors/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-direct-children-only](basic-direct-children-only.kav) | basic | positive | the direct child is bold, the grandchild isn't |
| [values-selectors.cases.toml](../values-selectors.cases.toml) | values | web oracle | four child selectors against one tree, one matching nothing |
