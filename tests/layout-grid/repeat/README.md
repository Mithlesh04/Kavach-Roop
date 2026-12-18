# roop.behaviour.grid-repeat

`repeat(auto-fill, …)` makes as many tracks as fit in the grid's width, gaps counted; `repeat(auto-fit, …)` does the same, then collapses the tracks no item uses, with their gaps, so the used `fr` tracks share the space ([CSS Grid 2 section 7.2.3.2](https://www.w3.org/TR/css-grid-2/#auto-repeat); [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). A fixed count, `repeat(3, 1fr)`, is in [track-sizing](../track-sizing/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [layout-auto-fill-and-fit.cases.toml](layout-auto-fill-and-fit.cases.toml) | layout | positive, 8 rows | auto-fill against auto-fit, fixed and minmax tracks, gaps |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | repeat forms × gap × width (one narrower than a track) × item count, full |
| n/a | basic | | the table's first row is the simplest use |
| n/a | misuse | | two auto repeats in one list are in `styles/grid-template-columns/` |
