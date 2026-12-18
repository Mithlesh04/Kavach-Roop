# layout-position

Positioned layout: `relative`, `absolute`, `fixed` (to the window) and `sticky`, the `inset` properties, and `z-index`, as CSS 2 and CSS Position 3 say ([API 3.2](../../docs/api/03-layout-and-text.md#32-what-is-supported)). Cases print `app.layout()`; z-index cases print who got a click, since the layout dump has no stacking order ([API 9.3](../../docs/api/09-testing.md#93-dumps)).

Cases with `Do.Scroll` print positions after the scroll, as each box's border box is then. The web oracle plays the template's `Do` events too ([format.md](../format.md#expected-results-from-the-web)), so scrolled matrices take `expect_from = "web"` like the others.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [relative/](relative/README.md) | behaviour | 1 case, 1 table, 1 matrix | offsets that move a box and nothing else |
| [absolute/](absolute/README.md) | behaviour | 4 cases, 1 table, 1 matrix | the nearest positioned ancestor, insets, auto sizes |
| [fixed/](fixed/README.md) | behaviour | 2 cases, 1 matrix | placed against the window, unmoved by scrolling |
| [sticky/](sticky/README.md) | behaviour | 3 cases, 1 matrix | held inside the scroll box and its own section |
| [z-index/](z-index/README.md) | behaviour | 2 cases, 1 table | what is on top, by clicks |
