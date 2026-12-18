# css.visibility

`visibility: hidden` hides a box but keeps its place in the layout. It inherits, and a child may set `visible` again. A hidden element is left out of the accessibility tree ([API 8.3](../../../docs/api/08-accessibility.md#83-what-is-left-out)). Outside tables, `collapse` behaves as `hidden`.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-hidden-keeps-space](basic-hidden-keeps-space.kav) | basic | positive | a hidden div keeps its 16px; the next stays below it |
| [basic-visible-child-of-hidden](basic-visible-child-of-hidden.kav) | basic | positive | only the `visible` child of a hidden div is read aloud |
| [misuse-invisible](misuse-invisible.kav) | misuse | negative | `visibility: invisible` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 6 rows | inherited, visible again, `collapse`, `initial`, `unset`, under `display: none` |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | own visibility × parent's × display, pairwise |
