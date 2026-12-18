# css.font-weight

`font-weight` is `normal` (400), `bold` (700), a number from 1 to 1000, or `bolder` and `lighter`, which step from the parent's weight. It inherits, and `app.style` always gives the number. Under the test app every font is Ahem, so weight doesn't change the layout ([API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)). `b`, `strong` and headings are bold by their default style ([API 2.4](../../../docs/api/02-styles.md#24-which-declaration-wins)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-bold](basic-bold.kav) | basic | positive | `bold` is 700 and `normal` 400 |
| [misuse-heavy](misuse-heavy.kav) | misuse | negative | `font-weight: heavy` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 12 rows | 1, 1000, 450, `inherit`, `bolder` and `lighter` from each band |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | own weight × parent's × element with a default weight, pairwise |
