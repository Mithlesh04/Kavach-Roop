# css.selector.active

`:active` matches an element while the primary button is held down on it ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). Tests hold it with `Do.PointerDown` and let go with `Do.PointerUp` ([9.2](../../../docs/api/09-testing.md#92-scripted-events-do)).

| Case | Category | Check | About |
|---|---|---|---|
| [states.cases.toml](states.cases.toml) | states | positive, 5 rows | before, while pressed, after release, after a click, pressed elsewhere |
