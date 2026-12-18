# roop.behaviour.a11y-states

The states a node can have are `focused`, `disabled`, `checked`, `mixed`, `expanded`, `selected`, `required`, `invalid`, `readonly` and `protected`, and a control has a `value` ([API 8.4](../../../docs/api/08-accessibility.md#84-states-and-actions)). `app.a11y()` writes the states that are set, in that order, then `value="…"` when the value is not empty ([API 9.3](../../../docs/api/09-testing.md#93-dumps)). Controls take `required`, `readonly` and `invalid` (aria-invalid); a checkbox takes `indeterminate` (state `mixed`, which wins over `checked`); every element takes `expanded: Bool?` and `selected: Bool?` (aria-expanded, aria-selected). `protected` is a password field's, in [input/text](../../input/text/README.md). Screen reader actions are in [reader-actions](../reader-actions/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [a11y-states.cases.toml](a11y-states.cases.toml) | a11y | positive, 24 rows | each state, values, and the order they print in |
