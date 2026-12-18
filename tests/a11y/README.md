# a11y

The accessibility tree ([API 8](../../docs/api/08-accessibility.md)) as `app.a11y()` writes it ([API 9.3](../../docs/api/09-testing.md#93-dumps)): roles, names, what is left out, states, heading levels, the `role` attribute, screen reader actions and the mistakes the framework reports. The dump follows WAI-ARIA 1.2, HTML-AAM and AccName exactly, where they differ from the API's own lists.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [roles/](roles/README.md) | behaviour | 37 cases | each element's role, from the catalog and in small trees |
| [names/](names/README.md) | behaviour | 25 cases | which source names an element: label, label element, alt, content, title |
| [left-out/](left-out/README.md) | behaviour | 33 cases | `hidden`, `display: none`, `visibility: hidden`, `hidden_from_readers` |
| [states/](states/README.md) | behaviour | 24 cases | every state, values and the order they print in |
| [headings/](headings/README.md) | behaviour | 7 cases | `h1` to `h6` and their levels |
| [role-attribute/](role-attribute/README.md) | type | 27 cases | `role: roop.Role.…` from the catalog; unknown roles and text refused |
| [reader-actions/](reader-actions/README.md) | event | 6 cases | `Do.Reader`: click, focus, set a value, scroll into view, step a range |
| [warnings/](warnings/README.md) | behaviour | 24 cases | controls with no name warn once per path; hidden controls don't; a label naming nothing; `img` needs `alt` |
