# css.cursor

`cursor` names the pointer's shape over an element: `auto`, `default`, `pointer`, `text`, `not-allowed`, `grab`, the resize shapes and the others CSS names. It inherits. A test app has no pointer to draw, so the cases read the computed value ([API 9.3](../../../docs/api/09-testing.md#93-dumps)); the shape on screen is checked in the `platform` tier.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-pointer-inherits](basic-pointer-inherits.kav) | basic | positive | a card's `pointer` reaches its text |
| [misuse-hand](misuse-hand.kav) | misuse | negative | `cursor: hand` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 8 rows | `auto`, `default`, `none`, `text`, `not-allowed`, `grab`, `col-resize`, upper case |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | own cursor × parent's × pointer-events × element, pairwise |
