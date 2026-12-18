# roop.handler.on_key

`on_key: fn(roop.KeyPress) -> roop.Handled` is called when a key is pressed while the element or something inside it has focus ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers)). Keys are named as the DOM's `KeyboardEvent.key` and `code` ([API 5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard)). What `Handled.Yes` stops is in [handled](../handled/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-arrow-keys-move](basic-arrow-keys-move.kav) | basic | positive | ArrowRight moves a marker; other keys are let through |
| [inputs-named-keys.matrix.toml](inputs-named-keys.matrix.toml) | inputs | positive, matrix | every named key of the catalog reaches it by name |
| [inputs-codes.cases.toml](inputs-codes.cases.toml) | inputs | positive, 12 rows | `key` and `code` of letters, digits, punctuation and named keys |
| [inputs-modifiers.cases.toml](inputs-modifiers.cases.toml) | inputs | positive, 7 rows | `ctrl`, `shift`, `alt`, `meta` and `repeat` |
| [inputs-shortcut-ctrl](inputs-shortcut-ctrl.kav) | inputs | positive | `Shortcut("Ctrl+S")` sets `ctrl` on Windows and Linux |
| [inputs-shortcut-cmd](inputs-shortcut-cmd.kav) | inputs | positive | `Shortcut("Ctrl+S")` sets `meta` on macOS |
| [edges-only-the-focused-element](edges-only-the-focused-element.kav) | edges | positive | a sibling's `on_key` is not called |
| [misuse-gives-nothing](misuse-gives-nothing.kav) | misuse | negative | a handler that gives no `Handled` |
