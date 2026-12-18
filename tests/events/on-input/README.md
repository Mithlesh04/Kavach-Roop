# roop.handler.on_input

`on_input` is a control's handler for every change of its value: `fn(String)`, the new value, for every kind of `input` (a range's value is a `String` too, as on the web) and for `textarea` ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). It is not called while text is composed ([API 5.6](../../../docs/api/05-events-and-input.md#56-composed-text-ime)). What a field shows when the value isn't given back, and each control's own cases, are in the [input](../../input/README.md) group.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-when-it-fires.cases.toml](inputs-when-it-fires.cases.toml) | inputs | positive, 13 rows | typing, Backspace, paste and commit call it; focus, caret moves, Enter, composing and blur don't |
| [misuse-number-for-text](misuse-number-for-text.kav) | misuse | negative | a text field's handler that takes an `Int` |
