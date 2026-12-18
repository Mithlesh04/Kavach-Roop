# roop.behaviour.position-absolute

`position: absolute` takes a box out of the flow and places it against its containing block: the padding box of the nearest ancestor whose `position` isn't `static`, or the window when there is none. Offsets, widths and margins are solved as CSS 2 sections 10.3.7 and 10.6.4 say: an auto size with both sides set stretches, an auto size otherwise shrinks to fit its content, auto margins centre, and with no offsets the box stays at its static position ([API 3.1, 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-nearest-positioned](basic-nearest-positioned.kav) | basic | positive | a badge in a card's top right corner, past a static wrapper |
| [basic-shrink-to-fit](basic-shrink-to-fit.kav) | basic | positive | a tip as wide as its text |
| [basic-no-positioned-ancestor](basic-no-positioned-ancestor.kav) | basic | positive | placed against the 400x300 window |
| [layout-insets.cases.toml](layout-insets.cases.toml) | layout | positive, 9 rows | offsets, stretching, over-constrained, auto margins, %, static place |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | ancestor position × its box × insets × sizes, pairwise |
| [edges-shrink-to-fit-wraps](edges-shrink-to-fit-wraps.kav) | edges | positive | long text takes the whole frame and wraps |
| n/a | misuse | | bad values are in `styles/position/` |
