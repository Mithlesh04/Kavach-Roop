# roop.handler.on_context_menu

`on_context_menu: fn(roop.Point)` is called when the secondary button is released over the element, or the menu key is pressed while it has focus ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers)). `Point { x: Float, y: Float }` is in the element's own CSS pixels. Where the menu key's point is isn't in the API yet, so no case reads it.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-right-click](basic-right-click.kav) | basic | positive | a right click calls it, never `on_click` |
| [inputs-menu-key](inputs-menu-key.kav) | inputs | positive | the menu key on a focused button |
| [inputs-where-the-point-is](inputs-where-the-point-is.kav) | inputs | positive | the point is the row's centre, in its own pixels |
| [misuse-text-instead-of-point](misuse-text-instead-of-point.kav) | misuse | negative | a handler that takes a `String` |
