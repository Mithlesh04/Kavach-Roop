# roop.behaviour.bidi

Text that mixes left-to-right and right-to-left scripts (Hebrew, Arabic) is ordered on each line by the Unicode Bidirectional Algorithm, UAX 9, as browsers order it: right-to-left words show right to left, spaces between them follow their neighbours, and digits after Arabic or Hebrew join their run ([API 3.3](../../../docs/api/03-layout-and-text.md#33-text)). A paragraph's direction comes from the global `dir` attribute (`Dir.Ltr`, `Dir.Rtl`, `Dir.Auto`, as HTML's) or CSS `direction` ([API 1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes)). `app.text()` gives each line in logical order, the order it was written ([API 9.3](../../../docs/api/09-testing.md#93-dumps)), so where things show is read from boxes, with `app.box`.

Every glyph is 1em wide in the test font, Hebrew and Arabic too ([API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)). The left-to-right cases are worked by hand (tier `core`); the right-to-left paragraphs take the web oracle, whose font gives every code point Ahem's square.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-text-in-logical-order](basic-text-in-logical-order.kav) | basic | positive | mixed text in `app.text()`, and its width |
| [layout-run-order.cases.toml](layout-run-order.cases.toml) | layout | positive, 7 rows | in a left-to-right line, where two spans go: Latin, Hebrew, mixed, digits after Hebrew and Arabic |
| [layout-rtl-paragraphs.cases.toml](layout-rtl-paragraphs.cases.toml) | layout | positive, 11 rows, web | right-to-left and `auto` paragraphs by `dir` and by CSS `direction` |
| n/a | misuse | | bidi has no wrong form of its own |
