# css.custom-properties

Custom properties (`--accent: #2563eb`) and `var(--accent, fallback)` work as in CSS: they inherit, a nearer declaration wins, and the fallback is used when the variable isn't set on the element ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). A `var()` naming a variable no rule declares is not a compile error, since another sheet may declare it ([API 2.1](../../../docs/api/02-styles.md#21-a-style-for-one-element-the-css-tag)): with no fallback, the declaration is invalid at computed-value time and the property acts as `unset`.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-accent-from-root](basic-accent-from-root.kav) | basic | positive | `--accent` on `:root`, read by `.btn` |
| [values.cases.toml](values.cases.toml) | values | positive, 12 rows | fallbacks, inheritance, the nearest declaration, unset with no fallback, nested `var()`, lengths, `calc()` |
| [edges-misspelled-with-fallback](edges-misspelled-with-fallback.kav) | edges | positive | a typo with a fallback compiles and falls back |
| [edges-misspelled-no-fallback](edges-misspelled-no-fallback.kav) | edges | positive | `var(--acent)` with no fallback compiles; `color` acts as `unset` and inherits, not the button's default colour |
