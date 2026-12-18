# roop.textarea

`textarea(value: String, rows, placeholder, on_input: fn(String), on_change: fn(String), …)` is a text field of several lines, as HTML's `<textarea>`, controlled as `input` is ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). Its role is `textbox` ([8.1](../../../docs/api/08-accessibility.md#81-roles)). Its text is its `value`; whether it takes `children` at all is not in the API, so no case gives it any. Other attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-note](basic-note.kav) | basic | positive | a named textarea and its value |
| n/a | forms | | one form, the call |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | defaults | web, row `textarea` | display, box and role, from the web oracle |
| [attrs-global-controls.matrix.toml](../attrs-global-controls.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump, beside `label` |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | attrs | | `rows` and `placeholder`: their types wait for the catalog |
| n/a | layout | | its size is the browser's: the oracle checks it in defaults-controls |
| [recipes-note-counter](recipes-note-counter.kav) | events | positive | `on_input` while typing |
| [basic-note](basic-note.kav) | a11y | positive | `textbox`, named, with its value |
| n/a | inputs, places, edges | | as `input`; edits are the `input/` group's |
| [misuse-value-int](misuse-value-int.kav) | misuse | negative | an `Int` as its value |
| [recipes-note-counter](recipes-note-counter.kav) | recipes | positive | characters left as the person types |
| n/a | stages | | nothing differs between stages |
