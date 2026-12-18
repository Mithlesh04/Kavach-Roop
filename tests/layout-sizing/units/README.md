# roop.behaviour.units

The length units the framework takes: `px`, `%`, `em`, `rem`, `vw`, `vh`, `vmin`, `vmax` and `ch`, as CSS Values 4 says; the others are `css-bad-unit` errors ([API 2.1, 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). `em` is the element's own font size (the parent's in `font-size`), `rem` the root's 16px, `ch` the width of Ahem's "0", 1em. Viewport units are of the window, so they change when `Do.Resize` resizes it. Each unit's size at a 16px font and a 400x300 window is the `px_at_16` field of [catalog/units.toml](../../../catalog/units.toml), which the first matrix reads.

| Case | Category | Check | About |
|---|---|---|---|
| [values-one-of-each.matrix.toml](values-one-of-each.matrix.toml) | values | positive, matrix | 1 of each fixed unit is its `px_at_16`, each |
| [values-font-relative.cases.toml](values-font-relative.cases.toml) | values | positive, 7 rows | em, rem, ch and % fonts under a 20px parent |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | unit × amount × property × font size × parent width, pairwise |
| [script-resize.cases.toml](script-resize.cases.toml) | script | positive, 6 rows | vw, vh, vmin, vmax, % and calc before and after `Do.Resize` |
| [misuse-refused-units.matrix.toml](misuse-refused-units.matrix.toml) | misuse | negative, matrix | every unit the catalog marks not taken is `css-bad-unit` |
