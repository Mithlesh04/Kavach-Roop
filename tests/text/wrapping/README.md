# roop.behaviour.text-wrapping

Text fills line boxes and wraps at break opportunities, as Unicode's line-breaking rules (UAX 14) and CSS Text 3 say: at spaces, after hyphens, and nowhere inside a word unless a style allows it. Spaces that end a line are removed, and runs of spaces collapse ([API 3.3](../../../docs/api/03-layout-and-text.md#33-text)). With Ahem, each character is 16px, so a line's width is its character count × 16 ([API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-wraps-at-spaces](basic-wraps-at-spaces.kav) | basic | positive | two lines, with their boxes |
| [layout-lines.cases.toml](layout-lines.cases.toml) | layout | positive, 8 rows, web | the line fragments `app.layout()` shows at widths around the break points (`app.text()` is `innerText`, which has no soft wraps) |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | texts with spaces, hyphens, slashes, punctuation × width × font size × padding, full |
| n/a | misuse | | text has no wrong form here; text that isn't wrapped in `text(...)` is in `elements/text/` |
