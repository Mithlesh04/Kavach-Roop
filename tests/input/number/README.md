# roop.input (number)

`input(kind: InputKind.Number)` takes `value: String` and `min`, `max` and `step` (each `Float?`, default `none`), and calls `on_input` and `on_change` as a text field does ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). ArrowUp and ArrowDown step the value within `min` and `max`, as on the web.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-keys.cases.toml](inputs-keys.cases.toml) | inputs | positive, 9 rows | arrows step by 1 or by `step`, stop at `min` and `max`, go below zero with no min; typed digits |
