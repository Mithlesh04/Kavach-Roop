# css.box-sizing

`box-sizing` says what `width` and `height` measure: the content alone (`content-box`, the initial value) or the content with padding and border (`border-box`). It doesn't inherit. With `border-box`, a box is never smaller than its padding and border.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-border-box](basic-border-box.kav) | basic | positive | the same width with each value: 100 and 130 wide |
| [misuse-padding-box](misuse-padding-box.kav) | misuse | negative | `box-sizing: padding-box` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 10 rows | padding bigger than the width, zero, percent, `max-width`, `min-height`, border, auto width |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | sizing × width × padding × border × parent's layout, pairwise |
