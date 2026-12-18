# roop.behaviour.math-functions

`calc()`, `min()`, `max()` and `clamp()` work out a size from lengths, percentages and numbers, as CSS Values 4 section 10 says; `clamp(MIN, VAL, MAX)` is `max(MIN, min(VAL, MAX))`, so MIN wins when it is larger than MAX ([API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

| Case | Category | Check | About |
|---|---|---|---|
| [values.cases.toml](values.cases.toml) | values | positive, 12 rows | each function, mixed units, nesting, clamp's edges |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | expressions × properties × parent width × font size, pairwise |
| n/a | basic | | the table's first row is the simplest use |
| n/a | misuse | | bad expressions are in `styles/width/` |
