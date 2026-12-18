# css.position

`position` is `static`, `relative`, `absolute`, `fixed` (to the window) or `sticky`, with `inset` and its sides placing the box ([API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). It doesn't inherit. Stacking order is [z-index/](../z-index/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-relative-offset](basic-relative-offset.kav) | basic | positive | `top` and `left` move a relative box and its text |
| [basic-absolute-badge](basic-absolute-badge.kav) | basic | positive | a badge in the top right corner of a relative card |
| [basic-fixed-to-window](basic-fixed-to-window.kav) | basic | positive | a fixed status bar on the window's bottom edge |
| [misuse-misspelled-absolute](misuse-misspelled-absolute.kav) | misuse | negative | `position: abslute` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 10 rows | zero, auto, negative, huge, percent, `inset`, em, `calc`, fractions |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | position × offsets × parent's position × parent's overflow, pairwise |
