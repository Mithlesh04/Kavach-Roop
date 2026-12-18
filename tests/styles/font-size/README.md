# css.font-size

`font-size` sets the size of an element's text. It inherits, as a length: `em` and `%` are worked out from the parent's size and `rem` from the root's, so `app.style` always gives px. Under the test app every font is Ahem, so each character is `font-size` wide and tall ([API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-em-chain](basic-em-chain.kav) | basic | positive | `2em` then `1.5em`: 32px then 48px |
| [basic-rem-ignores-parents](basic-rem-ignores-parents.kav) | basic | positive | `1.5rem` in a `2em` parent is 24px |
| [basic-text-grows](basic-text-grows.kav) | basic | positive | 32px Ahem text is 32 tall and 32 wide per character |
| [misuse-number-without-unit](misuse-number-without-unit.kav) | misuse | negative | `font-size: 16` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 11 rows | zero, huge, percent, em, rem, calc, `medium`, `inherit`, vw |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | size × parent's size × line-height, keywords included, pairwise |
