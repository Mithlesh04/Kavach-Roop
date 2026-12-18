# roop.summary

`summary(children: [Node] = [], …)` is the line of a `details` that is always shown, as HTML's `<summary>`: `display: list-item`, with a disclosure marker. Attributes: those of [API 1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). The basic case hides the marker with `list-style: none`, so the text dump holds only its text.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-in-details](basic-in-details.kav) | basic | positive | a closed details shows only its summary |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | a summary alone: display, box, role from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [attrs-open.cases.toml](../details/attrs-open.cases.toml) | layout, a11y | web | the summary in a closed and an open details |
| [events-toggle.cases.toml](../details/events-toggle.cases.toml) | events | positive | a click, Enter or Space on it calls its details' `on_toggle` |
| n/a | inputs, places, edges | | as every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `summary` | a `String` in `children` |
| [recipes-faq](../details/recipes-faq.kav) | recipes | positive | an FAQ of details, each opened from its summary |
| n/a | stages | | nothing differs between stages |
