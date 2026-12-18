# roop.input.placeholder

`placeholder: String` is the hint a text field or `textarea` shows while it is empty ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). `app.tree()` shows it as an attribute that isn't its default ([API 9.3](../../../docs/api/09-testing.md#93-dumps)). A field with no `label`, `label(for_id:)` or `title` takes its accessible name from its placeholder, as HTML-AAM says, so it is not an unnamed control ([API 8.2](../../../docs/api/08-accessibility.md#82-names), [API 8.5](../../../docs/api/08-accessibility.md#85-mistakes)). `input`'s `kind` defaults to `InputKind.Text`, so the tree leaves it out, and `app.tree()` starts at the node given to `show`.

| Case | Category | Check | About |
|---|---|---|---|
| [attrs.cases.toml](attrs.cases.toml) | attrs | positive, 4 rows | the placeholder in the tree, and as the name when nothing else names the field |
| [edges-empty-is-default](edges-empty-is-default.kav) | edges | positive | an empty placeholder is left out of the tree |
