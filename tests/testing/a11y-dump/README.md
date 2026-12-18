# roop.App.a11y

`app.a11y() -> String` prints the accessibility tree, one line per node, indented as `layout`: the role, the name in double quotes, then the states that are set, then `value="…"` when the value isn't empty, and `level=N` for a heading ([API 9.3](../../../docs/api/09-testing.md#93-dumps)). The tree follows WAI-ARIA 1.2, HTML-AAM and AccName as a browser makes it ([API 8](../../../docs/api/08-accessibility.md)): roles print as ARIA role names, generic elements (`div`, `span`, an unnamed `section` or `form`) are left out with their children shown at their level, text shows as `text "…"` except under roles whose children are presentational (a button, a checkbox, an image), and hidden elements are left out. States print in the order focused, disabled, checked, mixed, expanded, selected, required, invalid, readonly, protected.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-counter](basic-counter.kav) | basic | positive | the API's own example, after a click |
| [inputs-button-names-and-states.cases.toml](inputs-button-names-and-states.cases.toml) | inputs | positive, 6 rows | names from text, `label` and `title`; `disabled`; `hidden`; order |
| [inputs-states-in-order.cases.toml](inputs-states-in-order.cases.toml) | inputs | positive, 9 rows | `checked`, `mixed`, the order of states, `value=` only when not empty, a password as `protected`, a range as `slider` |
| [inputs-landmarks-and-generic](inputs-landmarks-and-generic.kav) | inputs | positive | `banner`, `navigation`, `main`, `contentinfo`; `div` and `span` left out |
| [attrs-heading-level](attrs-heading-level.kav) | attrs | positive | `level=2`, and the heading's text as a child |
| [attrs-value-of-a-field](attrs-value-of-a-field.kav) | attrs | positive | `focused` then `value="…"` |
| [attrs-visibility-hidden-left-out](attrs-visibility-hidden-left-out.kav) | attrs | positive | `visibility: hidden` is left out |
