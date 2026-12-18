# css.box-shadow

`box-shadow` draws shadows around (or, with `inset`, inside) an element's border box: offsets, then blur, spread and colour, several separated by commas. It doesn't inherit and takes no space in the layout. `app.style` writes it as a browser does, colour first and every length in px ([API 9.3](../../../docs/api/09-testing.md#93-dumps)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-card-shadow](basic-card-shadow.kav) | basic | positive | a card's shadow as computed, and the card's unchanged box |
| [misuse-one-length](misuse-one-length.kav) | misuse | negative | `box-shadow: 2px gray` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 11 rows, web | none, zero, no colour, inset, spread, negative, huge blur, em, two shadows |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | shadow × radius × overflow, pairwise |
