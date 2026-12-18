# recipes/form-record

A form with many fields kept as one record: one `use_state(Profile())`, each field's `on_input` writing its own part with `d with { city: v }`, Save keeping a copy, and Reset writing the type's defaults back. The same `with` makes component props from a base record, since roop has no spread syntax (API 1.5). API [1.5](../../../docs/api/01-elements.md#15-components), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state); Kavach spec 2.4.

A text field's value is not in the text dump (it is `innerText`), so the Reset case checks the a11y dump, where a field with a value shows `value="…"`.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-fill-and-save](recipes-fill-and-save.kav) | recipes | positive | fill, tick, Save shows the saved record |
| [recipes-reset-to-defaults](recipes-reset-to-defaults.kav) | recipes | positive | Reset, a `ButtonKind.Button` that doesn't submit, empties every field |
| [recipes-button-props-with](recipes-button-props-with.kav) | recipes | positive | props records made with `with` |

The wizard's answers kept in one record are in [recipes/wizard](../wizard/README.md).
