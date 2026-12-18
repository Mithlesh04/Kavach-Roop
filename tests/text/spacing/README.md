# roop.behaviour.text-spacing

`letter-spacing` adds room after each character and `word-spacing` adds room to each space; both may be negative, and both change where lines wrap (CSS Text 3 section 8; [API 3.3](../../../docs/api/03-layout-and-text.md#33-text)). Whether the last letter of a line keeps its spacing differs between the CSS text and browsers, so the hand-worked table checks only which lines come out, which doesn't depend on it; the exact widths come from the web oracle.

| Case | Category | Check | About |
|---|---|---|---|
| [layout-lines.cases.toml](layout-lines.cases.toml) | layout | positive, 5 rows, web | wider and narrower spacing moves line breaks |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | letter-spacing × word-spacing × width × text, full |
| n/a | misuse | | bad values are in `styles/letter-spacing/` |
