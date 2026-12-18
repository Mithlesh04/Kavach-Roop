# roop.behaviour.inline-elements

Inline elements (`span`, `b`, `a`, `em`, `code`, `small`, …) sit in the line with the text around them, and a line may break inside them or at spaces around them, but not where there is no break opportunity, even across element edges. An inline element's box is split across the lines it spans; its horizontal padding, borders and margins take room only at its ends (CSS 2 section 9.4.2 and 10.8, CSS Text 3; [API 3.3](../../../docs/api/03-layout-and-text.md#33-text)). `display: inline-block` makes it one box that never splits.

`app.layout()` writes each fragment of an inline box and each text fragment as a line, with the box `Range.getClientRects()` gives it, so a span split over two lines is two lines ([API 9.3](../../../docs/api/09-testing.md#93-dumps)). `app.text()` has no soft wraps, so the line table reads `app.layout()` from the web oracle.

| Case | Category | Check | About |
|---|---|---|---|
| [layout-lines.cases.toml](layout-lines.cases.toml) | layout | positive, 6 rows, web | where lines break around span, b, a, em and code |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | element × its text × width × padding, margin, border, inline-block, font size, full |
| n/a | misuse | | a block element inside an inline one is in `elements/` |
