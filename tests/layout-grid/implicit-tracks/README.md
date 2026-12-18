# roop.behaviour.grid-implicit-tracks

Items that fall outside the declared tracks get implicit ones: more rows for auto-placed items, or rows and columns up to a line an item names. Their sizes are `grid-auto-rows` and `grid-auto-columns`, `auto` by default, and a list there repeats ([CSS Grid 2 section 7.6](https://www.w3.org/TR/css-grid-2/#auto-tracks); [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-auto-rows](basic-auto-rows.kav) | basic | positive | a third item starts an implicit 30px row |
| [basic-column-past-the-end](basic-column-past-the-end.kav) | basic | positive | column 4 makes two implicit 50px columns |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | auto row and column sizes × placements past and before the grid, full |
| n/a | misuse | | bad track sizes are in `styles/grid-auto-rows/` |
