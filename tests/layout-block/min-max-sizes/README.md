# roop.behaviour.min-max-sizes

`min-width`, `max-width`, `min-height` and `max-height` limit a block's size as CSS 2 sections 10.4 and 10.7 say: the size is worked out, then capped by the max, then raised by the min, so a min larger than the max wins. Percentages are of the containing block ([API 3.1, 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-min-beats-max](basic-min-beats-max.kav) | basic | positive | `min-width: 80px` beats `max-width: 50px` |
| [layout-width.cases.toml](layout-width.cases.toml) | layout | positive, 8 rows | widths, in px, %, em and auto |
| [layout-height.cases.toml](layout-height.cases.toml) | layout | positive, 7 rows | heights around one line of text, % of body |
| [layout-limits.matrix.toml](layout-limits.matrix.toml) | layout | positive, matrix, web | every limit × box-sizing × padding × keywords, pairwise |
| n/a | misuse | | bad values are in `styles/min-width/` and its siblings |
