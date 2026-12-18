# roop.textarea

`textarea` takes `value: String` (it has no `children`), `rows: Int = 2` and `placeholder`, and calls `on_input` and `on_change` as a text field does ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). Enter puts a line break in the text, so it never calls `on_change`; losing focus after a change does.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-lines.cases.toml](inputs-lines.cases.toml) | inputs | positive, 6 rows | typing, Enter, blur, pasted lines, Backspace over a line break |
