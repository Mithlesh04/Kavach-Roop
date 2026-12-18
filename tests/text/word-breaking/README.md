# roop.behaviour.word-breaking

A word longer than its line overflows, unless `overflow-wrap: break-word` or `anywhere` lets it break where it must, or `word-break: break-all` lets any two letters break. `anywhere` also lowers the box's min-content width; `break-word` doesn't (CSS Text 3 sections 5.2 and 5.5; [API 3.3](../../../docs/api/03-layout-and-text.md#33-text)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-anywhere-shrinks-min-content](basic-anywhere-shrinks-min-content.kav) | basic | positive | a min-content box with `anywhere` against `break-word` |
| [layout-lines.cases.toml](layout-lines.cases.toml) | layout | positive, 8 rows, web | the lines each rule gives, with and without spaces |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | word-break × overflow-wrap × text × box sizing, full |
| n/a | misuse | | bad values are in `styles/word-break/` |
