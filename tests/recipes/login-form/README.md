# recipes/login-form

A sign-in form and its forgot-password form: fields named by `label(for_id:)`, controlled values (`value` and `on_input`), a check on submit with a message, Enter handled by the form's `on_key` (it bubbles up from the focused field), a disabled button, and a welcome view that replaces the form. API [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [5.2](../../../docs/api/05-events-and-input.md#52-the-order-events-go-in), [5.3](../../../docs/api/05-events-and-input.md#53-form-controls), [8.2](../../../docs/api/08-accessibility.md#82-names).

`app.text()` is `innerText`, so a field's value is never in it and each `p` has a blank line around it. A `button` in a `form` submits it by default (`ButtonKind.Submit`, as on the web), and Enter in a single-line field inside it calls the form's `on_submit`; the older cases handle Enter with `on_key` and `Handled.Yes`, which also stops the submit.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-sign-in-with-enter](recipes-sign-in-with-enter.kav) | recipes | positive | type both fields, Enter signs in |
| [recipes-on-submit-with-button-or-enter](recipes-on-submit-with-button-or-enter.kav) | recipes | positive | `form(on_submit:)` runs for the submit button and for Enter; an `if` in the list literal |
| [recipes-sign-in-and-out](recipes-sign-in-and-out.kav) | recipes | positive | Continue, then Sign out brings the empty form back |
| [recipes-enter-on-empty-form-shows-error](recipes-enter-on-empty-form-shows-error.kav) | recipes | positive | Enter on the empty form shows the message |
| [recipes-error-then-success](recipes-error-then-success.kav) | recipes | positive | a message first, then a sign-in that clears it |
| [recipes-continue-waits-for-both-fields](recipes-continue-waits-for-both-fields.kav) | recipes | positive | a disabled button: no handler |
| [recipes-reset-link-a11y](recipes-reset-link-a11y.kav) | recipes | positive | the forgot-password form as a screen reader finds it |
| [recipes-reset-link-sent](recipes-reset-link-sent.kav) | recipes | positive | Send link replaces the form with a note |
