# focus

How focus moves: the Tab order, focus by a click and by code, `:focus-visible`, focus across renders and in other windows ([API 5.4](../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard)). The `on_focus` handler is in [events/on-focus](../events/on-focus/README.md).

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [tab-order/](tab-order/README.md) | behaviour | 17 cases | tree order, skipped elements, positive `tab_index`, Shift+Tab, wrapping |
| [click-focus/](click-focus/README.md) | behaviour | 9 cases | what a click focuses and what it leaves |
| [focus-by-code/](focus-by-code/README.md) | function | 9 cases | `roop.focus(id)`, `true` and `false` |
| [focus-visible/](focus-visible/README.md) | selector | 28 cases | `:focus-visible` after keys and clicks |
| [across-renders/](across-renders/README.md) | behaviour | 3 cases | focus kept by id, lost when the element leaves or is disabled |
| [windows/](windows/README.md) | behaviour | 7 cases | focus inside `window` elements, one focus per window |
