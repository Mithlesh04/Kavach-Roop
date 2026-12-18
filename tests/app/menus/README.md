# Menus

`menu_bar(children: [menu(...)])`, a child of the root, is the window's menu bar. `menu(label, children)` holds `menu_item(label, shortcut = "", disabled = false, checked = none, on_click)`, `menu_separator()` and nested menus. A shortcut is written `"Ctrl+S"`, and `Ctrl` means Cmd on macOS ([API 6.3](../../../docs/api/06-app-and-desktop.md#63-menus-and-the-tray)). Scripts pick items with `Do.Menu(path: "File/Save")` and press shortcuts with `Do.Shortcut` ([API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-menu-picks-item](basic-menu-picks-item.kav) | basic | positive | `Do.Menu(path: "File/Save")` calls the item's `on_click` |
| [nest-submenu-path](nest-submenu-path.kav) | nest | positive | a submenu's item through a three-part path |
| [inputs-shortcuts.cases.toml](inputs-shortcuts.cases.toml) | inputs | positive, 5 rows | shortcuts pressed once, twice, with Shift, unknown, without Ctrl |
| [edges-ctrl-means-cmd-on-macos](edges-ctrl-means-cmd-on-macos.kav) | edges | positive, macOS | Cmd+S runs a `Ctrl+S` item |
| [edges-ctrl-on-windows-and-linux](edges-ctrl-on-windows-and-linux.kav) | edges | positive, Windows and Linux | Ctrl+S runs a `Ctrl+S` item |
| [misuse-item-without-on-click](misuse-item-without-on-click.kav) | misuse | negative | `on_click` is required |
| [events-context-menu-pick](events-context-menu-pick.kav) | events | positive | `Do.RightClick` opens a `context_menu`, `Do.Menu(path: "Copy")` picks from it |
| [events-tray-click-and-menu](events-tray-click-and-menu.kav) | events | positive | `Do.Tray` calls the tray's `on_click`, `Do.Menu(path: "tray/Quit")` its item; needs the asset `assets/tray-16x16.png` |
| [states-disabled-item-calls-nothing](states-disabled-item-calls-nothing.kav) | states | positive | a `disabled` item, picked or by shortcut, calls nothing |
| [fails-path-names-nothing](fails-path-names-nothing.kav) | fails | failure | `Do.Menu(path: "File/Opn")` panics `no menu item "File/Opn"` |
