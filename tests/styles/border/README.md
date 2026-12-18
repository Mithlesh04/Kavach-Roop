# css.border

`border` sets the width, style and colour of all four sides at once; `border-top` and the others set one side. A border takes space only when its style is neither `none` nor `hidden`, and the style's initial value is `none`. `thin`, `medium` and `thick` are 1px, 3px and 5px. It doesn't inherit. Rounded corners are [border-radius/](../border-radius/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-solid-border](basic-solid-border.kav) | basic | positive | a 2px border makes the box 4px taller and moves the text in |
| [basic-width-needs-style](basic-width-needs-style.kav) | basic | positive | a width with no style takes no space |
| [misuse-width-without-unit](misuse-width-without-unit.kav) | misuse | negative | `border: 1 solid black` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 12 rows | width keywords, style alone, zero, `none`, `hidden`, one side, `double`, em, huge |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | width × style × colour × element with its default border, pairwise |
