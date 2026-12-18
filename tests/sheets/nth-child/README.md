# css.selector.nth-child

`:nth-child(an+b)` matches an element whose position among its siblings, counting from 1, is `a × n + b` for some `n` of 0 or more; `odd` and `even` are `2n+1` and `2n` ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), the `An+B` syntax of CSS Syntax 3). The `of S` form is not in the API's list.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-striped-rows](basic-striped-rows.kav) | basic | positive | `even` stripes the second of three rows |
| [values.cases.toml](values.cases.toml) | values | positive, 16 rows | every form of `an+b` over five rows: keywords, negative `a`, `0n`, past the end, spaces, upper case |
| [values-selectors.cases.toml](../values-selectors.cases.toml) | values | web oracle | `.item:nth-child(2)` and `li:nth-child(odd)` against one tree |
