# roop.behaviour.grid-auto-placement

Items without a set place go into the next free cells in the order `grid-auto-flow` says: by rows or by columns. Sparse packing (the default) never goes back to fill a hole; `dense` does. Items with one set line keep it and are placed by the other ([CSS Grid 2 section 8.5](https://www.w3.org/TR/css-grid-2/#auto-placement-algo); [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

| Case | Category | Check | About |
|---|---|---|---|
| [layout-flow.cases.toml](layout-flow.cases.toml) | layout | positive, 4 rows | a spanning banner leaves a hole: row, row dense, column, column dense |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | flow × track setups × spans and half-set places on two items, pairwise |
| n/a | basic | | the table's first row is the simplest use |
| n/a | misuse | | bad `grid-auto-flow` values are in `styles/grid-auto-flow/` |
