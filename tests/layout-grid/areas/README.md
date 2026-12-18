# roop.behaviour.grid-areas

`grid-template-areas` draws a grid's areas as strings, one per row, with `.` for an empty cell; `grid-area: name` puts an item in that area. Each named area must be a rectangle, or the declaration is invalid. A name no area has (for `grid-area`) means implicit lines, as on the web ([CSS Grid 2 section 7.3](https://www.w3.org/TR/css-grid-2/#grid-template-areas-property); [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). The CSS strings are written in single quotes, so they fit in `css"…"`.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-page-areas](basic-page-areas.kav) | basic | positive | header, sidebar, content and footer filling the window |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | five area maps × columns × rows × gap, full |
| [misuse-area-not-a-rectangle](misuse-area-not-a-rectangle.kav) | misuse | negative | an L-shaped area is `css-bad-value` |
