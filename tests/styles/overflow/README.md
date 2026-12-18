# css.overflow

`overflow` sets `overflow-x` and `overflow-y`: `visible`, `hidden`, `clip`, `scroll` or `auto`. Scroll bars are overlay bars that take no space ([API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). Any value but `visible` and `clip` makes a new block formatting context, so margins inside don't collapse through the box.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-hidden-keeps-margins-in](basic-hidden-keeps-margins-in.kav) | basic | positive | a card with `overflow: hidden` grows to hold its paragraph's margins |
| [basic-two-values](basic-two-values.kav) | basic | positive | `overflow: hidden auto` sets x then y |
| [misuse-misspelled-scroll](misuse-misspelled-scroll.kav) | misuse | negative | `overflow: scrol` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 8 rows | `visible` and `clip` beside a scrolling axis, shorthand, `initial` |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | overflow-x × overflow-y × panel size, pairwise |
