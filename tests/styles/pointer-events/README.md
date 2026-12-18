# css.pointer-events

`pointer-events: none` makes an element invisible to the pointer: a click lands on whatever is behind it. It inherits, so a child may set `auto` again. It changes only where a pointer event lands; the event then bubbles through every parent as usual ([API 5.2](../../../docs/api/05-events-and-input.md#52-the-order-events-go-in)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-click-passes-through](basic-click-passes-through.kav) | basic | positive | a click on a `none` button reaches the toolbar behind it only |
| [edges-child-auto-in-none-parent](edges-child-auto-in-none-parent.kav) | edges | positive | an `auto` button in a `none` panel gets the click, which bubbles to the panel |
| [misuse-off](misuse-off.kav) | misuse | negative | `pointer-events: off` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 4 rows | not set, inherited, `auto` again, `initial` |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | own value × parent's × visibility × element, pairwise |
