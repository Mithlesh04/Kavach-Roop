# css.letter-spacing

`letter-spacing` adds space between characters: `normal` or a length, negative included. It inherits as px, so `em` is worked out from the element that sets it. Where the extra space goes at the end of a line, and how it meets grapheme clusters, is the browser's answer, so layout cases take the web oracle ([API 3.3](../../../docs/api/03-layout-and-text.md#33-text)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-em-resolved](basic-em-resolved.kav) | basic | positive | `0.25em` of 16px is 4px, and a 32px child inherits 4px |
| [misuse-number-without-unit](misuse-number-without-unit.kav) | misuse | negative | `letter-spacing: 2` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 11 rows, web | `normal`, zero, negative, huge, em, one letter, wrapping, Devanagari, an emoji cluster |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | letter-spacing × word-spacing × text-align, pairwise |
