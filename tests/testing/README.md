# testing

The test app itself ([API 9](../../docs/api/09-testing.md)): its defaults, how `wait` steps through a script, what each scripted `Do` event does, the exact text of each dump, and that the same program gives the same dumps every time. Every other group relies on these, so each rule here is checked on its own, with the smallest program that shows it.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [test-app](test-app/README.md) | `roop.test_app` | 4 files, 7 cases | title "Test", 400 × 300, `Prefs()`, other titles and sizes |
| [wait](wait/README.md) | `roop.App.wait`, `roop.App.show`, `roop.Do.FinishTasks` | 8 files, 23 cases | one render to start, renders per script, `Loading` before `Done`, `finish_tasks: false`, effects, the clock and transitions, `show` before `wait` and twice |
| [do-handlers.cases.toml](do-handlers.cases.toml) | `roop.Do.*`, events | 18 rows | clicks, pointer steps, typing, paste, keys, Tab, focus, composed text, each seen by its handlers |
| [do-select-and-reader.cases.toml](do-select-and-reader.cases.toml) | `roop.Do.Select`, `roop.Do.Reader` | 5 rows | picking an option; a screen reader's click, focus, increment and decrement |
| [do-styles.cases.toml](do-styles.cases.toml) | `roop.Do.*`, states | 11 rows | `:hover`, `:active`, `:focus`, `:focus-visible` after each event |
| [do-window.cases.toml](do-window.cases.toml) | `roop.Do.Resize`, `roop.Do.Scale` | 4 rows | the window's size and the screen's scale |
| [fails-target-matches-nothing](fails-target-matches-nothing.kav) | `roop.Do`, fails | 1 | a target no element matches is a panic naming it |
| [fails-target-outside-the-window](fails-target-outside-the-window.kav) | `roop.Do`, fails | 1 | a pointer event on a target outside the window is a panic naming it |
| [layout-dump](layout-dump/README.md) | `roop.App.layout`, `roop.Do.Scroll` | 10 files, 22 cases | the line format, `display: none` and `contents`, `visibility: hidden`, line boxes, text fragments, numbers, positions after scrolling |
| [text-dump](text-dump/README.md) | `roop.App.text` | 3 files, 14 cases | `innerText`: blocks, paragraphs, soft wraps, hidden text, a field's value, `br` |
| [tree-dump](tree-dump/README.md) | `roop.App.tree` | 2 files, 12 cases | attributes, defaults left out, handlers, nesting, unions, roles, escapes |
| [a11y-dump](a11y-dump/README.md) | `roop.App.a11y` | 7 files, 20 cases | roles, names, states in order, `value=`, `level=`, landmarks, generic elements left out, `visibility: hidden` |
| [determinism](determinism/README.md) | `roop.behaviour.determinism` | 1 matrix, 9 combinations | the same dumps every run, both engines, every scale |

`Do.Prefs`, `Do.Drop`, `Do.DragOver`, `Do.DragOut`, `Do.Menu`, `Do.Tray`, `Do.Shortcut` and `Do.CloseWindow`, and the dumps `app.dragged_out()` and `app.frame_of()`, are checked where their features are: [app/prefs](../app/prefs/README.md), [app/drag-and-drop](../app/drag-and-drop/README.md), [app/menus](../app/menus/README.md), [app/window](../app/window/README.md) and [media/img](../media/img/README.md).

## Not covered yet

- `app.style()` formats: covered by the `styles/` and `sheets/` groups against the web oracle.
- `Do.Reader` with `SetValue` and `ScrollIntoView`: whether `SetValue` calls `on_input` once or once per grapheme is not in the API.
