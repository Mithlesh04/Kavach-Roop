# roop.behaviour.flex-reverse

`row-reverse` and `column-reverse` swap main-start and main-end, so the first item goes at the right or the bottom, and `flex-start` packs there; `start` and `end` stay the writing mode's edges. `wrap-reverse` swaps cross-start and cross-end, so new lines go above or to the left ([CSS Flexbox 1 sections 5.1, 5.2](https://www.w3.org/TR/css-flexbox-1/#flex-direction-property); [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

| Case | Category | Check | About |
|---|---|---|---|
| [layout.cases.toml](layout.cases.toml) | layout | positive, 7 rows | both reverse directions with `flex-start`, `flex-end` and `start` |
| [layout-wrap-reverse.matrix.toml](layout-wrap-reverse.matrix.toml) | layout | positive, matrix, web | four directions × `wrap`, `wrap-reverse` × `align-content`, full |
| n/a | basic | | the table's first rows are the simplest use |
| n/a | misuse | | bad values are in `styles/flex-direction/` |
