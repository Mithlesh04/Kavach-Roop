# roop.legend

`legend(children: [Node] = [], …)` is the caption of a `fieldset`, as HTML's `<legend>`: the fieldset's first legend sits on its top border and names its group ([API 8.2](../../../docs/api/08-accessibility.md#82-names)). Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-caption](basic-caption.kav) | basic | positive | a legend and the fieldset's content, in the text dump |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | a legend alone: display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | its place on the fieldset's border is checked by the oracle ([fieldset](../fieldset/README.md)) |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `legend` | `on_click` |
| [a11y-legend-names.cases.toml](../fieldset/a11y-legend-names.cases.toml) | a11y | web, 2 rows | it names its group |
| n/a | inputs, places, edges | | as every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `legend` | a `String` in `children` |
| [basic-shipping](../fieldset/basic-shipping.kav) | recipes | positive | a legend over a field, in the fieldset folder |
| n/a | stages | | nothing differs between stages |
