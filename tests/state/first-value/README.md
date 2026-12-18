# roop.behaviour.first-value

`use_state(first)` and `use_ref(first)` use `first` only at the first render of their id; later renders ignore it. The argument is still worked out at every render, as every argument of a call is (Kavach spec 3.10). API [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-used-by-the-first-render-only](basic-used-by-the-first-render-only.kav) | basic | positive | the first value changes each render, the count doesn't follow it |
| [edges-the-argument-is-worked-out-each-render](edges-the-argument-is-worked-out-each-render.kav) | edges | positive | a call as the first value runs at every render |
| [leaving-the-tree: edges-coming-back-starts-fresh](../leaving-the-tree/edges-coming-back-starts-fresh.kav) | edges | positive | a component that comes back starts from `first` again |
| n/a | misuse, fails | | any value of the type is a correct first value |
