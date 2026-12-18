# roop.behaviour.grid-line-placement

`grid-column` and `grid-row` place an item by line numbers (from 1, or from -1 at the end), by `span`, and by line names, including the `-start` and `-end` names an area makes. A start after the end is swapped, and a line past the explicit grid makes implicit tracks ([CSS Grid 2 section 8.3](https://www.w3.org/TR/css-grid-2/#line-placement); [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-named-lines](basic-named-lines.kav) | basic | positive | an article between named lines, and a full-width banner |
| [layout-grid-column.cases.toml](layout-grid-column.cases.toml) | layout | positive, 8 rows | numbers, spans, negative lines, swapped lines |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | column × row placements, named and implicit lines, full |
| n/a | misuse | | `span 0` and the like are in `styles/grid-column/` |
