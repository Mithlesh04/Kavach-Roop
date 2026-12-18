# roop.input (range)

`input(kind: InputKind.Range)` takes `value: String`, as on the web (`"50"`; the program converts with `Float(s)`), and `min`, `max` and `step` (each `Float?`, default `none`), and calls `on_input: fn(String)` with the new value ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). The keys move it as on the web: the arrows by one step, Home and End to the ends. With no `min`, `max` or `step`, the range is 0 to 100 by 1, and the value `""` means the midpoint, as HTML's defaults.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-arrow-keys.cases.toml](inputs-arrow-keys.cases.toml) | inputs | positive, 9 rows | each arrow, the ends, the empty value, a letter |
| [inputs-home-and-end.cases.toml](inputs-home-and-end.cases.toml) | inputs | positive, 2 rows | Home and End, on Windows and Linux |
| [misuse-number-handler](misuse-number-handler.kav) | misuse | negative | a handler that takes a `Float` |
