# roop.handler.on_change

`on_change: fn(roop.Change)` is every control's handler for a finished change, with `type Change { value: String, checked: Bool }`, as React's `e.target.value` and `e.target.checked` ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). A text field calls it when it loses focus or Enter is pressed after a change; a checkbox or radio when it is toggled, with `checked`; a `select` when an option is picked. The other controls' own cases are in the [input](../../input/README.md) group.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-text-field.cases.toml](inputs-text-field.cases.toml) | inputs | positive, 10 rows | blur, Enter and Tab after a change call it once with `value`; no change, no call |
| [inputs-checkbox.cases.toml](inputs-checkbox.cases.toml) | inputs | positive, 6 rows | clicks and Space toggle `checked`; Enter, focus and right clicks don't |
| [misuse-bool-for-change](misuse-bool-for-change.kav) | misuse | negative | a checkbox handler that takes a `Bool` instead of a `roop.Change` |
