# roop.behaviour.scrolling

`Do.Scroll(target: target, dx: dx, dy: dy)` scrolls a box as a wheel would ([API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do)). A scroll container (`overflow` `auto` or `scroll`) moves its content by the scroll, stopping at the top and at the end of its content; a wheel doesn't scroll an `overflow: hidden` box, and nothing scrolls an `overflow: clip` box ([CSS Overflow 3](https://www.w3.org/TR/css-overflow-3/#scroll-container)). A scroll needs a render, and `app.layout()` then shows each box where it is after the scroll; a box scrolled out of view keeps its line, outside its scroller's box ([API 9.1, 9.3](../../../docs/api/09-testing.md#93-dumps)). The cases print the dump after the loop, the state after the last `wait`.

| Case | Category | Check | About |
|---|---|---|---|
| [script-scroll-by.cases.toml](script-scroll-by.cases.toml) | script | positive, 7 rows | down, past the end, up at the top, hidden and clip |
| [script-sideways](script-sideways.kav) | script | positive | a strip scrolled 120px sideways |
| [script-two-scrolls-add-up](script-two-scrolls-add-up.kav) | script | positive | three scrolls add up; text lines move with their box |
| [layout-scrolled.matrix.toml](layout-scrolled.matrix.toml) | layout | positive, matrix, web | overflow × dx × dy × content, pairwise; the oracle plays the scroll |
| n/a | misuse | | a target nothing matches is a panic, in `testing/` |
