# roop.behaviour.equal-values

When the queued writes leave a state's value `==` to what it was, no render happens for it. Kavach's own `==` decides (Kavach spec 1.8): a new list, dict or record with equal contents is equal, a dict's order doesn't count, and `NaN` is never equal, so writing it over itself renders again. API [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state).

| Case | Category | Check | About |
|---|---|---|---|
| [edges.cases.toml](edges.cases.toml) | edges | positive, 9 rows | `Int`, text, list, reordered dict, record, enum, `none`; by `set` and by `update`; only the first click renders, for focus |
| [edges-nan-is-never-equal](edges-nan-is-never-equal.kav) | edges | positive | `NaN` over `NaN` renders on every click |
| [render-causes: edges-an-equal-value](../../render/render-causes/edges-an-equal-value.kav) | edges | positive | one equal write from an effect |
| [batching: mix-writes-and-triggers](../../state/batching/mix-writes-and-triggers.matrix.toml) | mix | positive | writes that change the value and change it back |
