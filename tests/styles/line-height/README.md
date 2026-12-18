# css.line-height

`line-height` sets the height of each line box: `normal`, a number (times the font size), a length or a percentage. It inherits. A number passes to children as a number; a length or percentage passes as the parent's px. With the Ahem test font, `normal` is 1em ([API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)), and `app.style` gives every value but `normal` in px, as a browser does.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-number-sets-line](basic-number-sets-line.kav) | basic | positive | `line-height: 2` makes a 32 tall line |
| [basic-number-inherits-as-number](basic-number-inherits-as-number.kav) | basic | positive | a number scales with the child's font; `2em` doesn't |
| [misuse-negative](misuse-negative.kav) | misuse | negative | `line-height: -1.2` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 9 rows | `normal`, 0, 1, 1.5, px, percent, em, `calc`, huge |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | line-height × a span's size × its vertical-align, in a wrapped paragraph, pairwise |
