# css.border-radius

`border-radius` rounds an element's corners. It is a shorthand for the four corner properties, takes lengths and percentages, and a second set after `/` for elliptical corners. It doesn't inherit and doesn't change layout. `app.style` reads the corners, as a browser's `getComputedStyle` does ([API 9.3](../../../docs/api/09-testing.md#93-dumps)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-rounded-card](basic-rounded-card.kav) | basic | positive | one value rounds every corner; the box keeps its size |
| [misuse-negative-radius](misuse-negative-radius.kav) | misuse | negative | `-4px` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 8 rows | zero, percent, huge, em, two and four values, elliptical, fractions |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | radius × border width × overflow × box size, pairwise |
