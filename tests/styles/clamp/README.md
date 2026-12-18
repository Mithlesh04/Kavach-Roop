# css.clamp

`clamp(smallest, preferred, largest)` gives the preferred value, kept between the two limits; when the smallest is above the largest, the smallest wins, as CSS says. It is `max(smallest, min(preferred, largest))`, and those two functions are in the group's [min-max.cases.toml](../min-max.cases.toml). Each value may mix units and use `calc` ([calc/](../calc/README.md)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-fluid-width](basic-fluid-width.kav) | basic | positive | 50% of 400px lies between 100px and 300px |
| [misuse-two-arguments](misuse-two-arguments.kav) | misuse | negative | `clamp(100px, 50%)` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 9 rows | between, below, above, smallest above largest, vw, em, calc inside, equal, zero |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | property × each of the three values × parent width, pairwise |
