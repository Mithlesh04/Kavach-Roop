# css.font-family

`font-family` lists fonts to try, in order, ending best with a generic family (`serif`, `sans-serif`, `monospace`, `system-ui`). It inherits. A program's own fonts are given to `roop.open` ([API 7.4](../../../docs/api/07-media.md#74-fonts)). Under the test app every font is laid out as Ahem ([API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)), so these cases check the computed list, not the glyphs. Names in a `css"…"` tag are quoted with `'`, as a `"` would end the tag's text.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-family-list](basic-family-list.kav) | basic | positive | the list inherits as written; Ahem keeps 16px per character |
| [misuse-size-as-family](misuse-size-as-family.kav) | misuse | negative | `font-family: 16px` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 10 rows, web | generics, quotes, spaces, Devanagari, CJK and emoji names, a missing font, a long list |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | family × weight × style × element, pairwise |
