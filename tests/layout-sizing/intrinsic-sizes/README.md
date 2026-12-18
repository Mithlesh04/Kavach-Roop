# roop.behaviour.intrinsic-sizes

`min-content` is the narrowest a box can be without overflowing its content (its longest word); `max-content` is its content with no wrapping; `fit-content` is the room it has, but never below `min-content` nor above `max-content` (CSS Sizing 3 section 5; [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). With Ahem, "milk and bread" is 224px on one line and its longest word 80px.

| Case | Category | Check | About |
|---|---|---|---|
| [layout.cases.toml](layout.cases.toml) | layout | positive, 7 rows | the three keywords in roomy, tight and narrow frames: width and lines |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | property × keyword × text × frame × how the box is laid out, pairwise |
| n/a | basic | | the table's first row is the simplest use |
| n/a | misuse | | bad values are in `styles/width/` |
