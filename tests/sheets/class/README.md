# css.selector.class

A class selector, `.btn`, matches every element whose `class` attribute names `btn`; several classes, `.btn.primary`, need all of them on one element ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), the `class` attribute in [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes)). A class no sheet names is in [unknown-class/](../unknown-class/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-one-class](basic-one-class.kav) | basic | positive | `.btn` styles the button with the class, not its sibling |
| [forms-several-classes](forms-several-classes.kav) | forms | positive | `.btn.primary` needs both classes |
| [edges-extra-spaces](edges-extra-spaces.kav) | edges | positive | extra spaces in `class` change nothing |
| [values-selectors.cases.toml](../values-selectors.cases.toml) | values | web oracle | `.item` and `.item.done` against one tree, with the other selector forms |
