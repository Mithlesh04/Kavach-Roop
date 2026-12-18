# roop.behaviour.flex-alignment

How a flex container places its items: `flex-direction`, `flex-wrap`, `justify-content` along the main axis, `align-items` across it, `align-content` between lines, and `gap`, as [CSS Flexbox 1](https://www.w3.org/TR/css-flexbox-1/) and CSS Box Alignment 3 say ([API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported): every flexbox property is supported). The big matrix reads the keyword axes from the catalog's `samples`, so a value added there is tested here too.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-justify-center](basic-justify-center.kav) | basic | positive | two boxes centred in a row |
| [layout-justify.cases.toml](layout-justify.cases.toml) | layout | positive, 10 rows | every `justify-content` distribution, with and without `gap` |
| [layout-align-items.cases.toml](layout-align-items.cases.toml) | layout | positive, 5 rows | `align-items` with fixed and auto heights |
| [layout-container.matrix.toml](layout-container.matrix.toml) | layout | positive, matrix, web | direction × wrap × justify × align-items × align-content × gap, 3-wise |
| [misuse-display-flexx](misuse-display-flexx.kav) | misuse | negative | `display: flexx` is `css-bad-value` |
