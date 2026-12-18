# recipes/settings-page

A settings page: checkboxes, radios that share a `name`, a range slider, and a theme that follows the system's dark mode through `roop.prefs()` unless the person picks one. Each control is controlled: it shows the value state gives it. API [5.3](../../../docs/api/05-events-and-input.md#53-form-controls), [6.6](../../../docs/api/06-app-and-desktop.md#66-system-settings), [9.2](../../../docs/api/09-testing.md#92-scripted-events-do).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-notification-checkboxes](recipes-notification-checkboxes.kav) | recipes | positive | three checkboxes, two clicks, the a11y dump |
| [recipes-text-size-radios](recipes-text-size-radios.kav) | recipes | positive | radios pick a size; the preview's computed font size |
| [recipes-dark-mode-follows-system](recipes-dark-mode-follows-system.kav) | recipes | positive | `Do.Prefs` turns the system dark; the page follows |
| [recipes-dark-mode-override](recipes-dark-mode-override.kav) | recipes | positive | Light picked while the system is dark |
| [recipes-volume-range-keys](recipes-volume-range-keys.kav) | recipes | positive | ArrowRight moves the slider one step; the value is a `String` |
| [recipes-language-picker](recipes-language-picker.kav) | recipes | positive | a `select` whose options come from a `for` in the list literal; `Do.Select` picks one |

Checkboxes and radios take `on_change: fn(roop.Change)` and read `change.checked`; a `select` reads `change.value`.
