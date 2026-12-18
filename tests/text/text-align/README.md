# roop.behaviour.text-align

`text-align` places each line in its box: `left`, `right`, `center`, `start` and `end` (the line's start and end, left and right in left-to-right text), and `justify`, which spreads every line but the last (CSS Text 3 section 6; [API 3.3](../../../docs/api/03-layout-and-text.md#33-text)). A single line is a last line, so `justify` alone places it as `start` does. The catalog has no `direction` or `text-align-last`, so right-to-left paragraphs aren't tested here (see [bidi](../bidi/README.md)).

A justified line's box is its laid-out width ([API 9.3](../../../docs/api/09-testing.md#93-dumps)); justified lines that are spread are in the web matrix.

| Case | Category | Check | About |
|---|---|---|---|
| [layout.cases.toml](layout.cases.toml) | layout | positive, 6 rows | every value on one line |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | text-align × text-indent × width × text, full |
| n/a | basic | | the table's first rows are the simplest use |
| n/a | misuse | | bad values are in `styles/text-align/` |
