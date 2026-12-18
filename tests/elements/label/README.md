# roop.label

`label(for_id: String = "", children: [Node] = [], …)` is a control's caption, as HTML's `<label for>`: inline text whose `for_id` names the control's `id`. HTML's `for` is `for_id`, as `for` is a Kavach keyword. The control takes the label's text as its name ([API 8.2](../../../docs/api/08-accessibility.md#82-names)), and a click on the label focuses the control, as on the web. A control with no name is a warning ([8.5](../../../docs/api/08-accessibility.md#85-mistakes)), which the cases use to check the name. Other attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The `label:` attribute every element takes is a different thing: a name given directly.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-names-input](basic-names-input.kav) | basic | positive | the input is named, so no warning |
| n/a | forms | | one form, the call |
| [defaults-phrasing.cases.toml](../defaults-phrasing.cases.toml) | defaults | positive, row `label-display` | inline |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-phrasing.cases.toml](../layout-phrasing.cases.toml) | layout | positive, row `label` | an inline box as wide as its text |
| [events-click-focuses-input](events-click-focuses-input.kav) | events | positive | a click focuses the named input |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `label` | `on_click` |
| n/a | a11y | | how the label node itself shows in the a11y dump (HTML-AAM gives it no role) is left to the oracle in defaults |
| n/a | inputs, places, edges | | as every element: [div](../div/README.md) |
| [misuse-for](misuse-for.kav) | misuse | negative | `htmlFor` instead of `for_id` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `label` | a `String` in `children` |
| n/a | misuse | | a `for_id` naming no element warns (8.5), but the warning's exact words are not given |
| [recipes-labelled-field](recipes-labelled-field.kav) | recipes | positive | a field component pairing label and input |
| n/a | stages | | nothing differs between stages |
