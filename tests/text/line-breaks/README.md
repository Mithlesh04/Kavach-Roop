# roop.behaviour.line-breaks

`br()` is HTML's `<br>`: it ends the line it is in, whatever `white-space` says, and a `br` at the very end of a block adds no empty line. Spaces around it are removed with the line's end and start ([API 1.2](../../../docs/api/01-elements.md#12-text), HTML's rendering section, CSS Text 3 section 4.1). Line breaks written in the text itself are in [white-space](../white-space/README.md).

A line box that holds only a `br` (two in a row, or one first) is the layout line `"" x,y 0x16` ([API 9.3](../../../docs/api/09-testing.md#93-dumps)); those cases, and a `br` at the very end, are in the web matrix.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-two-lines](basic-two-lines.kav) | basic | positive | two lines, 32px tall |
| [layout-lines.cases.toml](layout-lines.cases.toml) | layout | positive, 4 rows | between texts, two breaks, inside a span, with spaces around |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | br placements × white-space × width, full |
| n/a | misuse | | `br` takes no children: `br(children: …)` is in `elements/br/` |
