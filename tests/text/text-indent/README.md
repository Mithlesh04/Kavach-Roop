# roop.behaviour.text-indent

`text-indent` moves the first line of a block in from its start by a length or a percentage of the block's width, which leaves that line less room; a negative indent moves it out and gives it more (CSS Text 3 section 8.1; [API 3.3](../../../docs/api/03-layout-and-text.md#33-text)). It combines with `text-align` in the [text-align matrix](../text-align/layout.matrix.toml).

| Case | Category | Check | About |
|---|---|---|---|
| [layout.cases.toml](layout.cases.toml) | layout | positive, 5 rows | 0, px, %, an indent that moves a word down, a negative indent |
| n/a | basic | | the table's second row is the simplest use |
| n/a | misuse | | bad values are in `styles/text-indent/` |
