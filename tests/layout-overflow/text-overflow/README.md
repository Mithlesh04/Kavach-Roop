# roop.behaviour.text-overflow

`text-overflow: ellipsis` ends a line that is cut off by its box with "…", when the box doesn't show what overflows (`overflow` other than `visible`) and the text stays on one line (`white-space: nowrap` or `pre`). `clip`, the initial value, just cuts it ([CSS Overflow 3 section 7.1](https://www.w3.org/TR/css-overflow-3/#text-overflow); [API 3.3](../../../docs/api/03-layout-and-text.md#33-text)). The box's size never changes.

How `app.layout()` and `app.text()` write a line that ends in an ellipsis isn't in [API 9.3](../../../docs/api/09-testing.md#93-dumps) yet, so no hand-worked case shows the cut text; the matrix's results come from the web oracle.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-computed](basic-computed.kav) | basic | positive | the computed value, and the box keeps its 80px |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | width × ending × white-space × overflow × text, pairwise |
| n/a | misuse | | bad values are in `styles/text-overflow/` |
