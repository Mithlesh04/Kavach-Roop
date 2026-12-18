# roop.behaviour.writes-while-rendering

A state written during a render, in a component's own body, panics with `a state was written while rendering`. Writes belong in handlers and effects, which run outside the render. API [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state).

| Case | Category | Check | About |
|---|---|---|---|
| [fails.cases.toml](fails.cases.toml) | fails | failure, 4 rows | `set`, `update`, a set of the same value, a set under `if` |
| [fails-in-a-child-component](fails-in-a-child-component.kav) | fails | failure | a child writes its parent's state while rendering |
| [use-state: mix-loaded-by-an-effect](../../hooks/use-state/mix-loaded-by-an-effect.kav) | basic | positive | the fix: write in an effect |
| [batching](../batching/README.md) | basic | positive | the fix: write in a handler |

The `set-equal-value` row panics though the value doesn't change: the rule is about when the write is made, not what it does. A `Ref`'s `set` in the body is left out: the API doesn't say (4.4).
