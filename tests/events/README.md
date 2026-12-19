# events

Every handler of [API 5.1](../../docs/api/05-events-and-input.md#51-handlers) and the control handlers of [API 5.3](../../docs/api/05-events-and-input.md#53-form-controls), the order events go in ([API 5.2](../../docs/api/05-events-and-input.md#52-the-order-events-go-in)), and the scripted events of [API 9.2](../../docs/api/09-testing.md#92-scripted-events-do) that target elements.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [on-click/](on-click/README.md) | handler | 20 cases | `roop.handler.on_click`: clicks, Enter and Space |
| [on-double-click/](on-double-click/README.md) | handler | 3 cases | `roop.handler.on_double_click`; two clicks are never a double click in a test |
| [on-context-menu/](on-context-menu/README.md) | handler | 4 cases | `roop.handler.on_context_menu`: right click, the menu key, the point |
| [on-pointer/](on-pointer/README.md) | handler | 10 cases | `roop.handler.on_pointer`: what reaches it, the path of a click |
| [on-wheel/](on-wheel/README.md) | handler | 8 cases | `roop.handler.on_wheel` |
| [on-key/](on-key/README.md) | handler | 24 cases and a matrix | `roop.handler.on_key`: key names, codes, modifiers |
| [on-focus/](on-focus/README.md) | handler | 15 cases | `roop.handler.on_focus`; it doesn't bubble |
| [on-drop/](on-drop/README.md) | handler | 7 cases | `roop.handler.on_drop` |
| [on-input/](on-input/README.md) | handler | 14 cases | `roop.handler.on_input`: when it is called and when not |
| [on-change/](on-change/README.md) | handler | 17 cases | `roop.handler.on_change` and `roop.Change` on text fields and checkboxes |
| [bubbling/](bubbling/README.md) | behaviour | 57 cases | child first, then each parent |
| [stop-and-prevent/](stop-and-prevent/README.md) | behaviour | 81 cases | `stop()` and `prevent()` on every event |
| [on-before/](on-before/README.md) | handler | 2 cases | `roop.handler.on_before`: the way in |
| [on-outside/](on-outside/README.md) | handler | 1 case | `roop.handler.on_outside`: a press elsewhere |
| [disabled/](disabled/README.md) | behaviour | 11 cases | a disabled control's click reaches no handler |
| [handler-panics/](handler-panics/README.md) | behaviour | 3 cases | a panic in a handler is caught and its writes dropped |
| [handler-errors/](handler-errors/README.md) | behaviour | 3 cases | a handler that can fail is refused |
| [handler-forms/](handler-forms/README.md) | behaviour | 3 cases | lambdas, named functions, functions that make handlers |
| [do-events/](do-events/README.md) | type | 251 cases | `roop.Do` events × elements, and targets that match nothing |
