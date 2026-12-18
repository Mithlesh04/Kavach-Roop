# roop.behaviour.empty-text

`text("")` and text of only collapsible spaces make no line box, so a block holding nothing else is 0px tall and `app.layout()` shows no text line for it (CSS 2 section 9.4.2, CSS Text 3 section 4.1; [API 1.2, 3.3](../../../docs/api/03-layout-and-text.md#33-text)). Under `white-space: pre` and the like, the spaces are kept and make a line.

| Case | Category | Check | About |
|---|---|---|---|
| [edges-empty-string](edges-empty-string.kav) | edges | positive | `text("")` takes no space |
| [edges-only-spaces](edges-only-spaces.kav) | edges | positive | three spaces collapse to nothing |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | display × white-space × empty and space-only content, full |
| n/a | basic | | the edges cases are the simplest use |
| n/a | misuse | | `text()` with no value is an `arguments` error, in `elements/text/` |
