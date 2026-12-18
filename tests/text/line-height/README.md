# roop.behaviour.line-height

`line-height` sets how tall each line box is: `normal` (1em in Ahem), a length, a number or a percentage of the font size. A line with a bigger font or a taller line-height inside it grows to hold it (CSS 2 section 10.8; [API 3.3, 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)).

The hand-worked table prints the box's height with `app.box`, which is certain. A text fragment's box is the one `Range.getClientRects()` gives ([API 9.3](../../../docs/api/09-testing.md#93-dumps)), which hand work would have to derive from font metrics, so full dumps with a line-height other than `normal` come from the web oracle.

| Case | Category | Check | About |
|---|---|---|---|
| [layout-heights.cases.toml](layout-heights.cases.toml) | layout | positive, 7 rows | two lines at normal, px, number, %, em, small and 0 |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | line-height × font size × a span with its own font, line-height and vertical-align, full |
| n/a | basic | | the table's first row is the simplest use |
| n/a | misuse | | bad values are in `styles/line-height/` |
