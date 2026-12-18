# roop.fieldset

`fieldset(children: [Node] = [], …)` groups related controls, as HTML's `<fieldset>`: a block with the HTML standard's border and padding, whose role is `group` ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Its first `legend` child names the group. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes); HTML's `disabled` waits for the catalog.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-shipping](basic-shipping.kav) | basic | positive | a fieldset with a legend and a field, in the tree dump |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box (border, padding) and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | its legend sits on its border, a layout of its own: checked by the oracle in defaults |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `fieldset` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `fieldset` | the role `group` |
| [a11y-label.cases.toml](../a11y-label.cases.toml) | a11y | positive, row `fieldset` | named by `label` |
| [a11y-legend-names.cases.toml](a11y-legend-names.cases.toml) | a11y | web, 2 rows | named by its legend, or not named |
| n/a | inputs, places, edges | | children work as for every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `fieldset` | a `String` in `children` |
| [recipes-address](recipes-address.kav) | recipes | positive | two named groups of fields and a summary |
| n/a | stages | | nothing differs between stages |
