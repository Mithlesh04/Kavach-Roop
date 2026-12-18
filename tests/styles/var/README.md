# css.var

`var(--name)` puts a custom property's value into another property; `var(--name, fallback)` takes the fallback when `--name` isn't set ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). Custom properties inherit, and the nearest rule wins. The value is checked only where it is used: one that doesn't fit there makes the property `unset`, as CSS says. Declaring custom properties, and the cascade, are in the `sheets/` group; this folder is about the values that use them.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-accent-from-root](basic-accent-from-root.kav) | basic | positive | `--accent` on `:root` colours a link |
| [basic-fallback](basic-fallback.kav) | basic | positive | an unset `--brand` takes the fallback |
| n/a | misuse | | a `var()` naming no declared variable compiles (API 2.1); [sheets/custom-properties/](../../sheets/custom-properties/README.md) checks what it does |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 8 rows | nearest wins, unused fallback, in `calc`, em worked out where used, a wrong type unsets, nested fallback |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | value × where it is set × property × how it is used × font size, pairwise |
