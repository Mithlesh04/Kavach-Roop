# roop.behaviour.grid-alignment

In a grid, `justify-content` and `align-content` move the tracks inside the grid when they don't fill it; `justify-items` and `align-items` align each item in its cell, and `justify-self` and `align-self` override that for one item. An item with an auto size stretches unless aligned otherwise ([CSS Box Alignment 3](https://www.w3.org/TR/css-align-3/), CSS Grid 2 section 11; [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). The matrix reads every axis from the catalog's `samples`.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-justify-content-center](basic-justify-content-center.kav) | basic | positive | two columns centred in the grid |
| [basic-item-centred-in-its-cell](basic-item-centred-in-its-cell.kav) | basic | positive | a price shrinks to its text and sits in the middle of its cell |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | the six alignment properties, pairwise |
| n/a | misuse | | bad values are in each property's `styles/` folder |
