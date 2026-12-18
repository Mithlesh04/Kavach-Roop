# roop.option

`option(value: String, children: [Node] = [], …)` is one choice of a `select`, as HTML's `<option>`: its `value` is what the select reports, its text what a person reads ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). Its role is `option`, whose text is presentational. HTML's `selected` and `disabled` wait for the catalog: the select's `value` chooses. Other attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-from-data](basic-from-data.kav) | basic | positive | options made from data |
| n/a | forms | | one form, the call |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | defaults | web, row `select` | an option in its select, from the web oracle |
| [attrs-global-controls.matrix.toml](../attrs-global-controls.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | options are drawn by the select's own list: nothing to lay out in the page |
| n/a | events | | no `Do` event picks an option ([select](../select/README.md)) |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | a11y | web | from the oracle |
| n/a | inputs, places, edges | | as every element: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `option` | a `String` in `children` |
| [misuse-options-list](../select/misuse-options-list.kav) | misuse | negative | Strings instead of options, in the select folder |
| n/a | recipes | | waits with the select's events |
| n/a | stages | | nothing differs between stages |
