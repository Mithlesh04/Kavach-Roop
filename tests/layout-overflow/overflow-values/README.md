# roop.behaviour.overflow

`overflow` (and `overflow-x`, `overflow-y`) decides what happens to content past a box's edges: `visible` shows it, `clip` cuts it off, and `hidden`, `scroll` and `auto` make the box a scroll container. It never changes a box's size or its children's places, since scroll bars are overlay bars that take no space ([API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). A scroll container starts a new block formatting context, so child margins stay inside it; `clip` doesn't. When one axis is a scroll container value, `visible` on the other computes to `auto` and `clip` to `hidden` ([CSS Overflow 3 section 3](https://www.w3.org/TR/css-overflow-3/#overflow-properties)).

| Case | Category | Check | About |
|---|---|---|---|
| [layout-boxes-keep-their-size.matrix.toml](layout-boxes-keep-their-size.matrix.toml) | layout | positive, matrix | every value, one and two keywords: the same dump, full |
| [layout-keeps-child-margins.cases.toml](layout-keeps-child-margins.cases.toml) | layout | positive, 5 rows | which values keep a child's margin inside |
| [values-computed-pairs.cases.toml](values-computed-pairs.cases.toml) | values | positive, 7 rows | `app.style` of x and y pairs |
| n/a | basic | | the matrix's `hidden` row is the simplest use |
| n/a | misuse | | bad values are in `styles/overflow/` |
