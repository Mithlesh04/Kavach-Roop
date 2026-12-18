# roop.form

`form(on_submit: fn(), children: [Node] = [], …)` groups the controls of one task, as HTML's `<form>`: a block. With a name it is the `form` landmark; without one it is generic (HTML-AAM, [API 8.1](../../../docs/api/08-accessibility.md#81-roles)). Enter in a single-line text field inside it, or a click on a submit button inside it (`button`'s `kind` is `ButtonKind.Submit` unless it says `Button`), calls `on_submit`; nothing reloads. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-sign-in](basic-sign-in.kav) | basic | positive | a named form with a field and a button |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `form` | two forms stack |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `form` | `on_click` |
| [events-submit.cases.toml](events-submit.cases.toml) | events | positive, 7 rows | Enter in the field, a click or Enter on the button, `ButtonKind.Button`, a disabled button, typing alone |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `form` | no name: generic |
| [a11y-label.cases.toml](../a11y-label.cases.toml) | a11y | positive, row `form` | a name makes it a form landmark |
| n/a | inputs, places, edges | | children work as for every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `form` | a `String` in `children` |
| [recipes-add-item](recipes-add-item.kav) | recipes | positive | Enter submits, the item joins a list, the field is cleared |
| n/a | stages | | nothing differs between stages |
