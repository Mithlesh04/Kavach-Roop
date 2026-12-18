# css.transform

`transform` moves, scales, rotates and skews an element's drawing without changing its place in the layout. It doesn't inherit. `app.style` gives it as a browser's `getComputedStyle` does: `none`, or one `matrix(a, b, c, d, e, f)` with percentages worked out from the element's own box ([API 9.3](../../../docs/api/09-testing.md#93-dumps)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-translate](basic-translate.kav) | basic | positive | `translate(10px, 20px)` as a matrix |
| [misuse-angle-without-unit](misuse-angle-without-unit.kav) | misuse | negative | `rotate(45)` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 11 rows | none, zero, negative, huge, percent of the own box, em, scale 0, flip, order |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | transform × origin × position, pairwise |
