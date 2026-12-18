# roop.behaviour.aspect-ratio

`aspect-ratio` gives a box a preferred ratio of width to height: when one size is set (or comes from the layout, as a block's auto width does) and the other is `auto`, the other follows the ratio. When both are set it does nothing, and content taller than the ratio allows makes the box taller unless `min-height` says otherwise (CSS Sizing 4 section 5; [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

| Case | Category | Check | About |
|---|---|---|---|
| [layout.cases.toml](layout.cases.toml) | layout | positive, 6 rows | the height from a px, %, or auto width; both sizes set; `auto` |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | ratio × set size × limits × content × how the box is laid out, pairwise |
| n/a | basic | | the table's first row is the simplest use |
| n/a | misuse | | bad ratios are in `styles/aspect-ratio/` |
