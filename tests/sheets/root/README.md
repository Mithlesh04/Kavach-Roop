# css.selector.root

`:root` matches the root of the window's document, so what it sets reaches every element through inheritance ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), inheritance in [2.4](../../../docs/api/02-styles.md#24-which-declaration-wins)). It is where custom properties are usually declared: [custom-properties/](../custom-properties/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-inherited-color](basic-inherited-color.kav) | basic | positive | a colour on `:root` reaches a paragraph |
| [values-selectors.cases.toml](../values-selectors.cases.toml) | values | web oracle | `:root` against one tree |
