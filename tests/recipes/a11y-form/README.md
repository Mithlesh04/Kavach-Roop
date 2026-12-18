# recipes/a11y-form

A form built for screen readers first: every field named by `label(for_id:)` (or `label:` where there is no visible caption), a message with the `Alert` role, focus moved to the field that needs fixing, and decorative images left out with `alt: ""`. The framework warns about a control with no name, once per path. API [8](../../../docs/api/08-accessibility.md), [5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-labelled-fields-give-no-warnings](recipes-labelled-fields-give-no-warnings.kav) | recipes | positive | every field named: no warning |
| [recipes-unnamed-field-warns](recipes-unnamed-field-warns.kav) | recipes | warning (run time) | a field with no name: the warning and its path |
| [recipes-error-moves-focus-to-the-field](recipes-error-moves-focus-to-the-field.kav) | recipes | positive | a message, and focus on the field |
| [recipes-alert-in-the-a11y-tree](recipes-alert-in-the-a11y-tree.kav) | recipes | positive | the message is an `alert` in the a11y dump |
| [recipes-decorative-image-is-left-out](recipes-decorative-image-is-left-out.kav) | recipes | positive | `alt: ""` leaves the image out |

A `label` element is generic in the a11y dump: it is left out and its text is a `text` line at its level. Role values are the WAI-ARIA names in UpperCamelCase (`roop.Role.Alert`), and `app.text()` is `innerText`, so the message `p` has a blank line around it.
