# roop.input (text fields)

`input()` is a text field: its `kind` defaults to `InputKind.Text`, and `Search`, `Email`, `Password`, `Url` and `Tel` work the same way. Each takes `value: String`, `placeholder` and `max_length`, calls `on_input: fn(String)` on every change and `on_change: fn(roop.Change)` when it loses focus or Enter is pressed after a change ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). They are controlled: a field shows the `value` it was given at the last render, so text the program doesn't give back is replaced at the next render. One `Do.Type` is one event, with no render between its graphemes. A password field is a `textbox` with the state `protected`, and its value is never shown. When `on_input` and `on_change` are called is in [events/on-input](../../events/on-input/README.md) and [events/on-change](../../events/on-change/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-type-and-give-back](basic-type-and-give-back.kav) | basic | positive | typed text given back shows in the field |
| [attrs-text-types.cases.toml](attrs-text-types.cases.toml) | attrs | positive, 5 rows | each text kind, its role and value |
| [edges-not-given-back](edges-not-given-back.kav) | edges | positive | a field held at `""` starts empty again after each render |
| [edges-changed-on-the-way](edges-changed-on-the-way.kav) | edges | positive | the program upper-cases what was typed |
| [edges-password-value-hidden](edges-password-value-hidden.kav) | edges | positive | a password field: `textbox`, `protected`, no value |
| [misuse-value-as-int](misuse-value-as-int.kav) | misuse | negative | an `Int` as `value` |
