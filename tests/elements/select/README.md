# roop.select

`select(value: String, on_change: fn(roop.Change), children: [Node] = [], …)` is a drop-down choice, as HTML's `<select>`, holding `option` children; its `value` is the chosen option's `value`, controlled as other controls are ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). Its role is `combobox` (HTML-AAM), checked by the oracle. Other attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

`Do.Select(target: target, value: value)` picks an option on every system ([9.2](../../../docs/api/09-testing.md#92-scripted-events-do)); what the arrow keys do on a closed select differs between systems, so no case uses them.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-cup-size](basic-cup-size.kav) | basic | positive | options as children, in the tree dump |
| n/a | forms | | one form, the call |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | defaults | web, row `select` | display, box and role, from the web oracle |
| [attrs-global-controls.matrix.toml](../attrs-global-controls.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump, beside `label` |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | its size is the browser's: the oracle checks it in defaults-controls |
| [events-select.cases.toml](events-select.cases.toml) | events | positive, 4 rows | `Do.Select`: a pick, the shown option, an option named by its text, a value not given back |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | a11y | web | `combobox` and its options, from the oracle |
| n/a | inputs, places, edges | | as every element: [div](../div/README.md) |
| [misuse-options-list](misuse-options-list.kav) | misuse | negative | an `options:` list of Strings |
| n/a | recipes | | waits with events |
| n/a | stages | | nothing differs between stages |
