# roop.button

`button(disabled: Bool = false, on_click: fn(), children: [Node] = [], …)` is a push button, as HTML's `<button>`: inline-block, with the browser's padding, border and font for buttons. Its role is `button`, named by its text; the text is presentational, so it has no `text` child in the accessibility tree ([API 8.1](../../../docs/api/08-accessibility.md#81-roles), [8.2](../../../docs/api/08-accessibility.md#82-names)). A click, Enter or Space calls `on_click`; a disabled button calls nothing, not even its parents' handlers ([5.1](../../../docs/api/05-events-and-input.md#51-handlers), [5.2](../../../docs/api/05-events-and-input.md#52-the-order-events-go-in)). Other attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

`kind: roop.ButtonKind = ButtonKind.Submit`, as on the web: a `Submit` button inside a `form` also calls the form's `on_submit`; outside a form it acts as `Button` ([form/events-submit.cases.toml](../form/events-submit.cases.toml)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-save](basic-save.kav) | basic | positive | a click calls `on_click` |
| n/a | forms | | one form, the call |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | defaults | web, row `button` | display, box and role, from the web oracle |
| [attrs-disabled.cases.toml](attrs-disabled.cases.toml) | attrs | positive, 2 rows | enabled and disabled under a parent with `on_click` |
| [attrs-global-controls.matrix.toml](../attrs-global-controls.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump, beside `label` |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | buttons take the browser's own font and padding: the oracle checks the box in defaults-controls |
| [events-keys.cases.toml](events-keys.cases.toml) | events | positive, 4 rows | Enter and Space click it; other keys don't |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `button` | `on_click` |
| [a11y-names.cases.toml](a11y-names.cases.toml) | a11y | positive, 5 rows | name from text, texts joined, title, label |
| [a11y-label.cases.toml](../a11y-label.cases.toml) | a11y | positive, row `button` | `label` wins over the text |
| n/a | inputs, places, edges | | as every element: [div](../div/README.md) |
| [fails-no-name](fails-no-name.kav) | fails | warning | no name: a warning on standard error |
| [misuse-on-press](misuse-on-press.kav) | misuse | negative | `onPress` instead of `on_click` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `button` | a `String` in `children` |
| [recipes-counter](recipes-counter.kav) | recipes | positive | the counter of API 4.1 |
| n/a | stages | | nothing differs between stages |
