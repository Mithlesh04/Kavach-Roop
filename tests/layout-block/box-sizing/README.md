# roop.behaviour.box-sizing

`box-sizing: content-box` (the initial value) makes `width` and `height` the content box's, so padding and border add to them; `border-box` makes them the border box's, and the content box is what is left, never below 0 ([CSS Box Sizing 3](https://www.w3.org/TR/css-sizing-3/#box-sizing); [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). How it meets `min-` and `max-` sizes is in [min-max-sizes](../min-max-sizes/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-border-box](basic-border-box.kav) | basic | positive | a 100x40 price tag with padding and border inside |
| [layout.cases.toml](layout.cases.toml) | layout | positive, 10 rows | both values × px, %, auto × padding and border, and a width smaller than both |
| n/a | misuse | | bad values are in `styles/box-sizing/` |
