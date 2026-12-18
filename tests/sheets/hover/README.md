# css.selector.hover

`:hover` matches the element under the pointer and each of its parents, as on the web ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). Tests move the pointer with `Do.Hover` and `Do.Unhover` ([9.2](../../../docs/api/09-testing.md#92-scripted-events-do)); a pointer event lands on the centre of its target.

| Case | Category | Check | About |
|---|---|---|---|
| [states.cases.toml](states.cases.toml) | states | positive, 6 rows | no pointer, on the row, on a child, on another row, leaving, moving on |
| [states-hover-variant](../../tw/variants/states-hover.kav) | states | positive | the `tw` tag's `hover:` variant |
