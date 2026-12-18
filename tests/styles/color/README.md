# css.color

`color` is the colour of an element's text, and the value of `currentcolor` for its other colours. It inherits. Its initial value is the system's text colour, black under the light settings a test app has ([API 9.4](../../../docs/api/09-testing.md#94-determinism)). `app.style` gives it as `rgb(…)` or `rgba(…)`, as a browser does ([API 9.3](../../../docs/api/09-testing.md#93-dumps)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-named-color](basic-named-color.kav) | basic | positive | `red` computes to `rgb(255, 0, 0)` |
| [basic-inherited-by-children](basic-inherited-by-children.kav) | basic | positive | a section's colour reaches its paragraph and span |
| [misuse-five-hex-digits](misuse-five-hex-digits.kav) | misuse | negative | `#6b728` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 13 rows | short hex, upper case, `transparent`, `currentcolor`, alpha, out of range |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | own colour × parent's colour × parent's opacity, pairwise |
