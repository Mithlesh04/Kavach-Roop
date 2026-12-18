# roop.input

`input(kind: InputKind = InputKind.Text, value, checked, label, …)` is a form control, as HTML's `<input>`: HTML's `type` is `kind`, a `roop.InputKind` variant, as `type` is a Kavach keyword ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). It is a void element: no `children`. Its value is controlled: it shows the `value` or `checked` of the last render, and typing or clicking asks for a change through `on_input` or `on_change`. Roles follow HTML-AAM: `textbox`, `searchbox`, `spinbutton`, `checkbox`, `radio`, `slider` ([8.1](../../../docs/api/08-accessibility.md#81-roles)). Other attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). Text editing, the keyboard and composed text are the `input/` group's.

`value` is a `String` for every kind, as HTML's `input.value`: a range's value is `"50"`, and `""` means the midpoint. `on_input: fn(String)` gets the new value; `on_change: fn(roop.Change)` gets `Change { value, checked }`, React's `e.target`. Controls also take `required`, `readonly` and `invalid`, and a checkbox `indeterminate` (its state `mixed`).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-controlled-text](basic-controlled-text.kav) | basic | positive | typing, given back through state |
| n/a | forms | | one form, the call |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | defaults | web, 4 rows | text, checkbox, radio, number: box and role from the web oracle |
| [attrs-kind.cases.toml](attrs-kind.cases.toml) | attrs | positive, 19 rows | each kind's role and value; password, range, indeterminate, required, invalid, readonly, disabled |
| [attrs-global-controls.matrix.toml](../attrs-global-controls.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump, beside `label` |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | a control's size is the browser's: the oracle checks it in defaults-controls |
| [events-change.cases.toml](events-change.cases.toml) | events | positive, 4 rows | checkbox and radio clicks |
| [events-controlled.cases.toml](events-controlled.cases.toml) | events | positive, 3 rows | what is given back is what shows |
| [events-range.cases.toml](events-range.cases.toml) | events | positive, 12 rows | a range moved by keys and by a screen reader: `on_input` with the new value as a `String` |
| [attrs-kind.cases.toml](attrs-kind.cases.toml) | a11y | positive | roles, names, `checked`, values |
| n/a | inputs, places, edges | | as every element; edits and edge texts are the `input/` group's |
| [misuse-kind-text](misuse-kind-text.kav) | misuse | negative | `kind: "checkbox"` |
| [misuse-number-value](misuse-number-value.kav) | misuse | negative | an `Int` as a number input's value |
| [misuse-void-children.cases.toml](../misuse-void-children.cases.toml) | misuse | negative, row `input` | children on an input |
| [recipes-tea-search](recipes-tea-search.kav) | recipes | positive | a search box filtering a list |
| n/a | stages | | nothing differs between stages |
