# roop.behaviour.roles

Each element has the role HTML-AAM gives it, written in the `role` field of the catalog's element files, and printed as its ARIA role name ([API 8.1](../../../docs/api/08-accessibility.md#81-roles), [API 9.3](../../../docs/api/09-testing.md#93-dumps)). The dump follows WAI-ARIA 1.2, HTML-AAM and AccName exactly: generic elements (`div`, `span`, `b`, `i`, `small`, `pre`, an unnamed `section` or `form`, an `a` with no `href`, an `li` outside a list) are left out and their children shown at their level. Text children show as `text "…"`, except under roles whose children are presentational (button, checkbox, radio, img, option, progressbar, slider, separator, …): a link keeps its text as a child, a button doesn't. A list item's text is its child, not its name. A top-level `header` is `banner` and `footer` is `contentinfo`. Roles given with the `role` attribute are in [role-attribute](../role-attribute/README.md); headings in [headings](../headings/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [a11y-landmarks-and-groups.matrix.toml](a11y-landmarks-and-groups.matrix.toml) | a11y | positive, 10 combinations | landmarks, lists, fieldsets and quotes with a label, role from the catalog |
| [a11y-structure.cases.toml](a11y-structure.cases.toml) | a11y | positive, 27 rows | whole small trees: text, generic elements left out, named sections, every input kind |
