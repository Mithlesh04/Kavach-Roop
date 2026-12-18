# roop.behaviour.flexing

How flex items share a line: `flex-grow` hands out free space by grow factor, `flex-shrink` takes away overflow by shrink factor times flex basis, and an item never shrinks below its automatic minimum size (its min-content size, unless it is a scroll container or sets `min-width`). This is "Resolving Flexible Lengths", [CSS Flexbox 1 section 9.7](https://www.w3.org/TR/css-flexbox-1/#resolve-flexible-lengths), and section 4.5 for the automatic minimum ([API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

| Case | Category | Check | About |
|---|---|---|---|
| [layout-grow.cases.toml](layout-grow.cases.toml) | layout | positive, 8 rows | grow factors, zero and % bases, factors summing below 1 |
| [layout-shrink.cases.toml](layout-shrink.cases.toml) | layout | positive, 6 rows | shrink factors weighted by basis, `flex-shrink: 0` |
| [layout-min-content-clamp.cases.toml](layout-min-content-clamp.cases.toml) | layout | positive, 4 rows | a word stops shrinking, unless `min-width: 0` or `overflow: hidden` |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | direction × size × `flex` × width × min size × content, pairwise |
| n/a | misuse | | bad `flex` values are in `styles/flex/` |
