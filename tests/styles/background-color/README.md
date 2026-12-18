# css.background-color

`background-color` fills an element's border box. It doesn't inherit, and its initial value is `transparent`, which `app.style` gives as `rgba(0, 0, 0, 0)` ([API 9.3](../../../docs/api/09-testing.md#93-dumps)). The `background` shorthand sets it too.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-card-background](basic-card-background.kav) | basic | positive | `#fff7ed` computes to `rgb(255, 247, 237)` |
| [basic-not-inherited](basic-not-inherited.kav) | basic | positive | a paragraph in a coloured card stays transparent |
| [misuse-unknown-color-name](misuse-unknown-color-name.kav) | misuse | negative | `light-blue` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 8 rows | not set, `currentcolor`, the shorthand before and after, alpha, `inherit` |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | background × colour × opacity, pairwise |
