# css.selector.descendant

A descendant selector, `.menu .item`, matches an `.item` anywhere inside a `.menu`, at any depth ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). Only a direct child is [child/](../child/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-items-in-the-menu](basic-items-in-the-menu.kav) | basic | positive | a link two levels inside the menu matches, one outside doesn't |
| [values-selectors.cases.toml](../values-selectors.cases.toml) | values | web oracle | `.menu .item` and `.menu li` against one tree |
