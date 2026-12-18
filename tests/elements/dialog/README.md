# roop.dialog

`dialog(open: Bool = false, modal: Bool = false, on_close: fn(), children: [Node] = [], …)` is a box of content in the window, as HTML's `<dialog>`, and it is controlled: shown only while the program gives `open: true`. Its role is `dialog`, named by `label` ([API 8.1](../../../docs/api/08-accessibility.md#81-roles)). With `modal: true` it is shown as `showModal()` shows it: in the top layer, over a `::backdrop`, the rest of the window inert, and Escape calls `on_close`. Attributes: those of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes). A separate system window is the `window` element instead (API 6.2, the app group).

| Case | Category | Check | About |
|---|---|---|---|
| [attrs-open.cases.toml](attrs-open.cases.toml) | basic, attrs | positive, 4 rows | closed, `open: false`, open, open with a `label` |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | not open: `display: none`, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | an open dialog is placed by HTML's rendering rules (absolute, centred, padded): left to the web oracle |
| [events-modal.cases.toml](events-modal.cases.toml) | events | positive, 5 rows | Escape and a click behind, modal and not |
| [attrs-open.cases.toml](attrs-open.cases.toml) | a11y | positive | the `dialog` role, named by `label`, left out when closed |
| n/a | inputs, places, edges | | as every container: [div](../div/README.md) |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `dialog` | a `String` in `children` |
| [recipes-confirm-delete](recipes-confirm-delete.kav) | recipes | positive | a confirm dialog opened by a button and closed by its Yes |
| n/a | stages | | nothing differs between stages |
