# recipes/keyboard-shortcuts

Shortcuts belong to menu items: `menu_item(label:, shortcut: "Ctrl+S", on_click:)` in a `menu_bar` that is a child of the root. The same handler runs whether the person picks the item or presses its keys (`Ctrl` is Cmd on macOS), a disabled item calls nothing, and a checked item shows a state. API [6.3](../../../docs/api/06-app-and-desktop.md#63-menus-and-the-tray), [9.2](../../../docs/api/09-testing.md#92-scripted-events-do).

The handlers print what they do, and no dump is printed: the API doesn't say whether the menu bar appears in `app.text()` or `app.a11y()`.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-shortcut-runs-menu-item](recipes-shortcut-runs-menu-item.kav) | recipes | positive | Ctrl+S runs Save |
| [recipes-menu-pick-and-shortcut-agree](recipes-menu-pick-and-shortcut-agree.kav) | recipes | positive | `Do.Menu` and `Do.Shortcut` call the same handlers, in order |
| [recipes-checked-item-with-effect](recipes-checked-item-with-effect.kav) | recipes | positive | a checked item flips a state; an effect prints it |
| [recipes-disabled-item-ignores-shortcut](recipes-disabled-item-ignores-shortcut.kav) | recipes | positive | a disabled item's shortcut does nothing |
