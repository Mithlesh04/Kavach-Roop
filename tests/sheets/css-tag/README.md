# roop.css

`css"…"` is a tagged literal whose checker gives a `roop.Style` while compiling: a CSS declaration list for one element's `style` attribute ([API 2.1](../../../docs/api/02-styles.md#21-a-style-for-one-element-the-css-tag), Kavach spec 10.15). Each problem is a compile error at its place, code `literal`, with its kind in brackets; a test names both, `// error: literal/css-bad-value`. A declaration written twice keeps the last one, and keywords are read without regard to case. The same declarations through `roop.style(...)` give an equal value ([2.2](../../../docs/api/02-styles.md#22-values-known-only-while-running-uistyle)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-card-padding](basic-card-padding.kav) | basic | positive | the API's `card` style on a `div` |
| [forms.cases.toml](forms.cases.toml) | forms | positive, 10 rows | `css"…"` equals `style(...)` for lengths, colours, a keyword (in upper case too) and two declarations |
| [edges-duplicate-declaration](edges-duplicate-declaration.kav) | edges | positive | `color` twice: the last wins |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 12 rows | each kind of problem: `css-unknown-property`, `css-unsupported` (`float`, `display: table`, `column-count`, `cursor: url()`, `!important`), `css-bad-value`, `css-bad-unit`, `css-syntax` |
