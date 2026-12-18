# roop.select

`select` with `option` children takes `value: String` and calls `on_change: fn(roop.Change)` with the picked option's `value` ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). `option(value: String = <its text>, selected: Bool = false, disabled: Bool = false)`. `Do.Select(target: target, value: value)` picks an option on every system. A closed select also changes with the keys as on Windows and Linux; on macOS the arrows open its menu instead, so the key cases run on Windows and Linux only.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-keys.cases.toml](inputs-keys.cases.toml) | inputs | positive, 6 rows | arrows, End and type-ahead, on Windows and Linux |
| [inputs-pick.cases.toml](inputs-pick.cases.toml) | inputs | positive, 4 rows | `Do.Select` by value; an option's value defaults to its text |
| [misuse-text-child](misuse-text-child.kav) | misuse | negative | a `String` among its children |
