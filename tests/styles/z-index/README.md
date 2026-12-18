# css.z-index

`z-index` orders positioned boxes (and flex and grid items) front to back: `auto` or a whole number. It doesn't inherit. The box in front is the one a click lands on ([API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do): a pointer event lands on the centre of the target's box, and goes to what is on top there).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-higher-gets-the-click](basic-higher-gets-the-click.kav) | basic | positive | a click aimed at the lower layer reaches the higher one |
| [misuse-fraction](misuse-fraction.kav) | misuse | negative | `z-index: 1.5` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 7 rows | `auto`, 0, negative, the largest and smallest 32-bit values, `+5`, `initial` |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | z-index × position × opacity × parent's display, pairwise |
