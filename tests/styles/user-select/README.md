# css.user-select

`user-select` says whether a person can select an element's text: `auto`, `text`, `none`, `all` or `contain`. Its `auto` computes from the parent and the element, as CSS Basic User Interface says, so most cases take their result from the web oracle. Selection itself is checked in the `input/` group, where text editing is (API [5.5](../../../docs/api/05-events-and-input.md#55-text-editing)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-none](basic-none.kav) | basic | positive | `none` on a label computes to `none` |
| [misuse-boolean](misuse-boolean.kav) | misuse | negative | `user-select: false` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 6 rows, web | not set, `auto` under `none`, `text`, `all`, `contain`, `inherit` |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | own value × parent's × element, pairwise |
