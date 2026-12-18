# roop.behaviour.grid-track-sizing

How a grid sizes its tracks from `grid-template-columns` and `grid-template-rows`: fixed lengths and percentages, `fr` shares of the space left (a sum below 1 leaves some of it), `auto`, `min-content`, `max-content`, `fit-content()`, `minmax()` and `repeat()` with a count, with `gap` between tracks ([CSS Grid 2 section 12](https://www.w3.org/TR/css-grid-2/#algo-track-sizing); [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). `repeat(auto-fill)` and `auto-fit` are in [repeat](../repeat/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-content-sized-columns](basic-content-sized-columns.kav) | basic | positive | min-content, max-content and 1fr columns around Ahem text |
| [layout-fixed-and-flexible.cases.toml](layout-fixed-and-flexible.cases.toml) | layout | positive, 8 rows | px, %, fr, minmax, auto, repeat(3), fr below 1, overflow |
| [layout-content-sized.matrix.toml](layout-content-sized.matrix.toml) | layout | positive, matrix, web | column lists × row sizes × gap × grid width × content, pairwise |
| n/a | misuse | | bad track lists are in `styles/grid-template-columns/` |
