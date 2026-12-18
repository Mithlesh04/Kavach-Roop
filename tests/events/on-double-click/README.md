# roop.handler.on_double_click

`on_double_click: fn()` is called on a second click within the system's double-click time and distance ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers)). Each of the two clicks still calls `on_click` first, as on the web. Which other scripted events call it is in [do-events](../do-events/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-open-on-double-click](basic-open-on-double-click.kav) | basic | positive | two `on_click` calls, then one `on_double_click` |
| [edges-two-clicks-are-not-double](edges-two-clicks-are-not-double.kav) | edges | positive | two `Do.Click`s never make a double click |
| [misuse-takes-a-count](misuse-takes-a-count.kav) | misuse | negative | a handler with a parameter is refused |
