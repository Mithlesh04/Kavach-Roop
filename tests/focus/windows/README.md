# roop.behaviour.focus-in-windows

The content of a `window` element is laid out in its own system window, as its own `body` ([API 6.2](../../../docs/api/06-app-and-desktop.md#62-more-windows-the-window-element)), and focus moves in it as in the main window ([API 5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard)). Each window keeps its own focused element, and Tab stays within a window. `app.focused()` looks in the window last focused: the main one unless a `window` element was clicked or opened since.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-click-in-a-window](basic-click-in-a-window.kav) | basic | positive | a click focuses a field in a window |
| [inputs-focus-by-code](inputs-focus-by-code.kav) | inputs | positive | `roop.focus` finds an id in a window |
| [inputs-per-window.cases.toml](inputs-per-window.cases.toml) | inputs | positive, 5 rows | each window's own focus, Tab within a window, which window `app.focused()` reads |
