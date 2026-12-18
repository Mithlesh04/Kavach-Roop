# roop.input (radio)

`input(kind: InputKind.Radio)` takes `checked: Bool` and `name`, and calls `on_change: fn(roop.Change)` with `checked` ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). Radios with one `name` are a group, as on the web: the newly checked radio's `on_change` gets `checked: true`, arrow keys move within the group and check, and the group is one stop in the Tab order. The program keeps which one is checked.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-pick-a-size](basic-pick-a-size.kav) | basic | positive | a click on Large checks it alone |
| [inputs-keys-and-clicks.cases.toml](inputs-keys-and-clicks.cases.toml) | inputs | positive, 9 rows | clicks, arrows (wrapping), Tab into and out of the group, Space |
