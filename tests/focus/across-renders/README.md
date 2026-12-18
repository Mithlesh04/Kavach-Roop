# roop.behaviour.focus-across-renders

An element keeps focus across renders while it keeps its `id` among its siblings ([API 4.6](../../../docs/api/04-state-and-hooks.md#46-lists-and-keys), [API 1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes)); when it leaves the tree, or a focused control becomes `disabled`, nothing has focus and `app.focused()` gives `""` ([API 9.3](../../../docs/api/09-testing.md#93-dumps)). Which element keeps focus when siblings without ids move is not in the API yet.

| Case | Category | Check | About |
|---|---|---|---|
| [edges-kept-when-moved](edges-kept-when-moved.kav) | edges | positive | a hint added before the field doesn't take its focus |
| [edges-lost-when-removed](edges-lost-when-removed.kav) | edges | positive | a button that hides itself leaves nothing focused |
| [edges-lost-when-disabled](edges-lost-when-disabled.kav) | edges | positive | a button that disables itself loses focus |
