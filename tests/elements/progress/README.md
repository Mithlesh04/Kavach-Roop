# roop.progress

`progress(value: Float, …)` shows how far a task has gone, as HTML's `<progress>`: an inline-block bar, the `progressbar` role. Its attributes are not in the API yet; these cases take HTML's `value` as a `Float` (with HTML's default `max` of 1.0), until the catalog lists them. Other attributes: those of [API 1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-upload](basic-upload.kav) | basic | positive | a labelled bar in the tree dump |
| n/a | forms | | one form, the call |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | defaults | web, row `progress` | display, box and role, from the web oracle |
| [attrs-global-controls.matrix.toml](../attrs-global-controls.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | attrs | | `max`, and no value for an indeterminate bar, wait for the catalog |
| n/a | layout | | its size is the browser's: the oracle checks it in defaults-controls |
| n/a | events | | it takes the handlers every element takes and does nothing of its own |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | a11y | web | `progressbar` and how its value is written, from the oracle |
| n/a | inputs, places, edges | | edges (0, 1, past `max`) wait for the attribute list |
| [misuse-percent-text](misuse-percent-text.kav) | misuse | negative | `"40%"` as its value |
| n/a | recipes | | an upload bar fed by `use_task` belongs to the hooks group's recipes |
| n/a | stages | | nothing differs between stages |
