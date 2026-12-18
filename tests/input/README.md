# input

Controlled form controls ([API 5.3](../../docs/api/05-events-and-input.md#53-form-controls)), text editing ([API 5.5](../../docs/api/05-events-and-input.md#55-text-editing)) and composed text ([API 5.6](../../docs/api/05-events-and-input.md#56-composed-text-ime)). Every `input` kind takes `value: String` and calls `on_input: fn(String)` and `on_change: fn(roop.Change)`. When each control's handlers are called is in the [events](../events/README.md) group; their roles and states in [a11y](../a11y/README.md).

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [text/](text/README.md) | control | 10 cases | `roop.input` text kinds: controlled values, text not given back, passwords |
| [number/](number/README.md) | control | 9 cases | `roop.input` number: arrows step the value within `min` and `max` |
| [checkbox/](checkbox/README.md) | control | 4 cases | `roop.input` checkbox: checked, held, toggled by its label, indeterminate |
| [radio/](radio/README.md) | control | 10 cases | `roop.input` radio groups by name |
| [range/](range/README.md) | control | 12 cases | `roop.input` range: a `String` value, arrows, Home and End |
| [select/](select/README.md) | control | 11 cases | `roop.select` with `option` children, keys and `Do.Select` |
| [textarea/](textarea/README.md) | control | 6 cases | `roop.textarea`: line breaks, `on_change` on blur |
| [editing-keys/](editing-keys/README.md) | behaviour | 42 cases | caret keys, selection, select-all, cut, copy and paste |
| [graphemes/](graphemes/README.md) | behaviour | 25 cases | typing, caret steps and Backspace never split a grapheme cluster |
| [compose/](compose/README.md) | behaviour | 6 cases | input method composition: commit and cancel |
| [max-length/](max-length/README.md) | attribute | 9 cases | `roop.input.max_length` in UTF-16 units |
| [placeholder/](placeholder/README.md) | attribute | 5 cases | `roop.input.placeholder` in the tree dump and as a name |
