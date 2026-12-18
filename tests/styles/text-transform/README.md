# css.text-transform

`text-transform` changes the case of the text a person sees: `uppercase`, `lowercase`, `capitalize`, `full-width` or `none`. It inherits. The text in the tree stays as the program gave it; `app.text()` shows what is drawn, as a browser's `innerText` does ([API 9.3](../../../docs/api/09-testing.md#93-dumps)). Case mapping is Unicode's full mapping, so `ß` becomes `SS`.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-uppercase](basic-uppercase.kav) | basic | positive | `checkout` shows as `CHECKOUT` |
| [misuse-upper](misuse-upper.kav) | misuse | negative | `text-transform: upper` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 8 rows | `none`, `capitalize`, accents, `ß`, Greek, Devanagari, digits |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | own value × parent's × letter-spacing × text, pairwise |
