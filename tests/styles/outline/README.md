# css.outline

`outline` draws a line outside an element's border, as focus rings are: width, style and colour, with `outline-offset` moving it out or in. It takes no space in the layout and doesn't inherit. Whether a width counts when the style is `none` is the browser's answer, so those cases take the web oracle.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-takes-no-space](basic-takes-no-space.kav) | basic | positive | a 2px outline's colour and width; the box keeps its size |
| [misuse-points](misuse-points.kav) | misuse | negative | `outline: 2pt solid …` is `literal/css-bad-unit` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 9 rows, web | none, zero, style alone, width alone, keywords, huge, em, `auto`, `currentcolor` |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | outline × offset × border on a button, pairwise |
