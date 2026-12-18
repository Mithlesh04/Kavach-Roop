# The cascade

Which declaration an element gets, weakest first: its default style from the HTML standard, then the window's sheets (by specificity, then order), then its own `style` attribute ([API 2.4](../../../docs/api/02-styles.md#24-which-declaration-wins)). `inherit`, `initial` and `unset` work on every property. Item `roop.behaviour.cascade`. Two rules inside the sheets are [specificity/](../specificity/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-several-sheets](basic-several-sheets.kav) | basic | positive | a later sheet wins a tie, an earlier sheet's other declarations stay |
| [values-layers.cases.toml](values-layers.cases.toml) | values | positive, 12 rows | `h1`'s default `font-size`, `margin-top` and `font-weight` against sheet rules and the `style` attribute |
| [values-keywords.cases.toml](values-keywords.cases.toml) | values | positive, 9 rows | `inherit`, `initial` and `unset` on inherited and not inherited properties |
