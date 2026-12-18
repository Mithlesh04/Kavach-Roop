# app

The app and the desktop: `roop.open`, the `window` element, menus and shortcuts, the context menu and the tray, drag and drop, system settings, links and dialogs ([API 6](../../docs/api/06-app-and-desktop.md)). Most cases run on a test app; a case that needs a real window or the system's own parts is marked `Tier: platform`.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [open](open/README.md) | `roop.open` | 6 | the main window, `NoDisplay`, the capability, the same loop on a test app |
| [window](window/README.md) | `roop.window` | 7 | opened by rendering, closed by leaving out, `on_close`, its own layout, the main window closing, `modal` |
| [menus](menus/README.md) | `roop.menu_bar`, `roop.menu`, `roop.menu_item`, `roop.context_menu`, `roop.tray` | 10 files, 14 cases | `Do.Menu`, submenus, shortcuts, Ctrl as Cmd on macOS, the context menu, the tray, disabled items, a wrong path |
| [drag-and-drop](drag-and-drop/README.md) | `on_drop`, `:drop-target`, `drag_source` | 6 | files and text dropped, bubbling, the selector while dragging over, dragging out |
| [prefs](prefs/README.md) | `roop.prefs` | 4 files, 9 cases | dark mode, a change renders again, `@media` rules, the text scale |
| [links](links/README.md) | `a`, `on_link` | 5 | `on_link`, `app.links()`, Enter, no `href` |
| [dialogs](dialogs/README.md) | `std.app` from a handler | 3 | dialogs cancel at once, the capability |

## Not covered yet

- Real dialogs: each waits for a person.
- A second window's accessibility tree: `app.a11y()` takes no `window:`.
