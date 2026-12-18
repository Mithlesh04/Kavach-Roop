# roop.use_task

`use_task<I, T, E>(inputs: I, work: fn(I) -> T ! E) -> Load<T, E>` starts `work(inputs)` in a task after the render, when `inputs` changed, and gives `Load.Loading` until the task ends, then `Load.Done(value: value)`, `Load.Failed(error: error)` or `Load.Panicked(message: message)`. The task's end causes a render. In a test app, the next `wait` finishes every task in the order they started, so the `Loading` render always comes before the `Done` one. `I` and `T` must support `==`. API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks), [4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks), [9.1](../../../docs/api/09-testing.md#91-the-test-app).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-loads-a-total](basic-loads-a-total.kav) | basic | positive | `Loading`, then `Total 30` |
| [forms.cases.toml](forms.cases.toml) | forms | positive, 5 rows | a named function, a lambda with `try`, by name, type arguments, `roop.use_task` and `roop.Load` |
| n/a | layout | | made by the tool from the other cases |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 4 rows | a parameter, a tuple, a record, a list |
| [types.cases.toml](types.cases.toml) | types | positive, 5 rows | the work gives a `String`, a list, a record, an enum, an optional |
| [rules: misuse-no-equals](../rules/misuse-no-equals.cases.toml) | types | negative | inputs holding a function are refused |
| [nest-a-custom-hook](nest-a-custom-hook.kav) | nest | positive | `use_total_line` for two orders, its `use_task` as a `match`'s value |
| n/a | chain | | it gives a `Load`, read with `match` |
| [rules](../rules/README.md) | places | negative and positive | every place a hook is refused, and the keyed places allowed |
| [mix-two-tasks-one-render](mix-two-tasks-one-render.kav) | mix | positive | two tasks end in one `wait`: two renders in all |
| n/a | edges | | the edges of the values are in types; the edges of a task's life are in [state/task-results](../../state/task-results/README.md) |
| [misuse-reading-the-value-without-match](misuse-reading-the-value-without-match.kav) | misuse | negative | `load.value` on a union |
| [state: task-results](../../state/task-results/README.md) | fails | failure | the work fails, and a panic in it becomes `Panicked` |
| [recipes-order-search](recipes-order-search.kav) | recipes | positive | search orders, list the matches |
| [state: task-results](../../state/task-results/README.md) | script | positive | `Loading` then `Done`, render by render |
| n/a | stages | | the task runs while the program runs |

Inputs that change while a task runs (`finish_tasks: false`, `Do.FinishTasks`), the `Loading` render after they change, and a panic as `Load.Panicked` are in [state/task-results](../../state/task-results/README.md).
