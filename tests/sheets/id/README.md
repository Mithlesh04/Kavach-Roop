# css.selector.id

An id selector, `#total`, matches the element whose `id` is `total` ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), `id` in [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes)). Its weight against classes is in [specificity/](../specificity/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-one-id](basic-one-id.kav) | basic | positive | `#total` styles one paragraph |
| [values-selectors.cases.toml](../values-selectors.cases.toml) | values | web oracle | `#coffee` and `li:not(#tea)` against one tree |
