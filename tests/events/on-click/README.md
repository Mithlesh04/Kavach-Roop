# roop.handler.on_click

`on_click: fn()` is called when the primary button is pressed and released on the element, or when Enter or Space activates a focused button, link or control, as on the web ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers)). Every element takes it. The pointer events on each kind of element are in [do-events](../do-events/README.md); the order handlers run in is in [bubbling](../bubbling/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-count-clicks](basic-count-clicks.kav) | basic | positive | two clicks add 2 to a state |
| [inputs-ways-to-click.cases.toml](inputs-ways-to-click.cases.toml) | inputs | positive, 17 rows | clicks, press and release, Enter and Space, and what is not a click |
| [misuse-camel-case-name](misuse-camel-case-name.kav) | misuse | negative | `onClick` is refused |
| [misuse-call-instead-of-function](misuse-call-instead-of-function.kav) | misuse | negative | `on_click: count.set(0)` gives no function |
