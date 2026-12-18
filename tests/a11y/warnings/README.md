# roop.behaviour.a11y-warnings

The accessibility mistakes of [API 8.5](../../../docs/api/08-accessibility.md#85-mistakes). Those the types catch are compile errors: `img` without `alt`, and a role not in the catalog (in [role-attribute](../role-attribute/README.md)). A control whose name is empty when it renders gets a warning on standard error, once per element path: `roop: the input at body > form > input has no name`, where the path is the chain of tag names from `body`, with `#id` where an element has one. A placeholder names a field when nothing else does, as HTML-AAM says. Hidden controls (`hidden`, `display: none`) get no warning. A `label(for_id: "x")` naming no element gets `roop: label for "x" names no element`. `app.warnings()` gives the same lines ([API 9.3](../../../docs/api/09-testing.md#93-dumps)).

| Case | Category | Check | About |
|---|---|---|---|
| [a11y-unnamed-controls.cases.toml](a11y-unnamed-controls.cases.toml) | a11y | warning, 8 rows | each kind of control with no name, with and without an id |
| [a11y-named-controls.cases.toml](a11y-named-controls.cases.toml) | a11y | positive, 7 rows | each way to name a control, so no warning |
| [edges-hidden-controls.cases.toml](edges-hidden-controls.cases.toml) | edges | positive, 5 rows | hidden controls with no name warn about nothing |
| [edges-label-names-nothing](edges-label-names-nothing.kav) | edges | warning | a `label(for_id:)` with a typo |
| [edges-once-per-path](edges-once-per-path.kav) | edges | warning | four renders, one warning |
| [edges-two-unnamed-fields](edges-two-unnamed-fields.kav) | edges | warning | two paths, two warnings, in tree order |
| [misuse-image-without-alt](misuse-image-without-alt.kav) | misuse | negative | `img` with no `alt` |
