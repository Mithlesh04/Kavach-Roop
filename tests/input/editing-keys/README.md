# roop.behaviour.text-editing

Text fields edit as the platform's own fields do: the caret moves by character, word and line; Shift selects; select-all, cut, copy and paste use the system's shortcuts (Ctrl on Windows and Linux, Cmd on macOS, which `Do.Shortcut` reads `Ctrl` as) ([API 5.5](../../../docs/api/05-events-and-input.md#55-text-editing)). Every case types into an empty controlled field first, so the caret starts at the end, then reads the field's value from `app.a11y()`. A test app has its own clipboard, empty at start: copy and cut fill it, paste reads it, and `Do.Paste(target: target, text: text)` puts `text` on it, then pastes at the caret. Home, End and word moves differ on macOS, so they are a table of their own.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-edits.cases.toml](inputs-edits.cases.toml) | inputs | positive, 12 rows | arrows, Backspace, Delete, Space |
| [inputs-selection.cases.toml](inputs-selection.cases.toml) | inputs | positive, 11 rows | Shift with arrows, select-all, and what arrows do to a selection |
| [inputs-word-and-line.cases.toml](inputs-word-and-line.cases.toml) | inputs | positive, 9 rows | Home, End, Ctrl word moves and Ctrl+Backspace, on Windows and Linux |
| [inputs-clipboard.cases.toml](inputs-clipboard.cases.toml) | inputs | positive, 10 rows | `Do.Paste`, cut, copy and paste shortcuts on the test app's own clipboard |
