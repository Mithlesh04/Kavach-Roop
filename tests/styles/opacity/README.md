# css.opacity

`opacity` fades an element and everything inside it, from `0` (unseen) to `1`. It takes a number or a percentage, clamps values outside 0 to 1, and doesn't inherit. An element with `opacity: 0` still takes space, gets clicks and stays in the accessibility tree ([API 8.3](../../../docs/api/08-accessibility.md#83-what-is-left-out) leaves out only `hidden`, `display: none` and `visibility: hidden`).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-half-faded](basic-half-faded.kav) | basic | positive | `0.5` on a div; its child stays at `1` |
| [basic-zero-still-read-aloud](basic-zero-still-read-aloud.kav) | basic | positive | an `opacity: 0` button stays in the accessibility tree; a hidden one doesn't |
| [misuse-word-value](misuse-word-value.kav) | misuse | negative | `opacity: half` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 9 rows | 0, 1, `.5`, percent, above 1, negative, huge, `initial` |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | opacity × parent's opacity × visibility × display, pairwise |
