# roop.behaviour.position-sticky

`position: sticky` lays a box out in flow, then shifts it, as the nearest scrolling box scrolls, so that it stays inside the edges its `top`, `bottom`, `left` or `right` name, but never past the end of its own containing block (CSS Position 3 section 3.4; [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). Scrolling is played with `Do.Scroll` ([API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do)); the dump shows where boxes are after it.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-bottom-sticks-without-scrolling](basic-bottom-sticks-without-scrolling.kav) | basic | positive | a total row held at the bottom of a cart |
| [script-header-sticks](script-header-sticks.kav) | script | positive | a title stays at the top after a 50px scroll |
| [script-pushed-out-by-its-section](script-pushed-out-by-its-section.kav) | script | positive | the next section's title takes over; the last one leaves with its section |
| [layout-scrolled.matrix.toml](layout-scrolled.matrix.toml) | layout | positive, matrix, web | sticky sides × scroll amounts × title sizes; the oracle plays the `Do.Scroll`, full |
| n/a | misuse | | bad values are in `styles/position/` |
