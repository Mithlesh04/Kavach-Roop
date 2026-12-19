# roop.use_effect

`use_effect<I>(inputs: I, run: fn(I), cleanup: (fn(I))? = none)` runs `run(inputs)` after a render, when `inputs` is not `==` to its last run's, and always after the first render of its id. Before running again, and when its component leaves the tree, it runs the last run's `cleanup` with that run's inputs. Effects run in tree order, children before parents. In a test app they run at the start of the next `wait`. `I` must support `==`. API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks), [4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks), [9.1](../../../docs/api/09-testing.md#91-the-test-app).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-runs-after-the-render](basic-runs-after-the-render.kav) | basic | positive | the body prints, then the effect |
| [forms.cases.toml](forms.cases.toml) | forms | positive, 6 rows | by position, by name, a named function, `cleanup: none`, a type argument, `roop.use_effect` |
| n/a | layout | | made by the tool from the other cases |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 6 rows | a constant, a parameter, a state, a tuple, a derived number, a `Bool` |
| [types.cases.toml](types.cases.toml) | types | positive, 7 rows | `Int`, `String`, `Bool`, list, record, union, optional |
| [rules: misuse-no-equals](../rules/misuse-no-equals.cases.toml) | types | negative | inputs holding a function are refused |
| [nest-a-custom-hook](nest-a-custom-hook.kav) | nest | positive | `use_log` called twice |
| n/a | chain | | it gives nothing |
| [rules](../rules/README.md) | places | negative and positive | every place a hook is refused, and the keyed places allowed |
| [mix-an-effect-clamps-a-state](mix-an-effect-clamps-a-state.kav) | mix | positive | an effect writes the state it depends on |
| [edges-inputs-change-and-change-back](edges-inputs-change-and-change-back.kav) | edges | positive | home, cart, home: three runs |
| [misuse-in-a-handler](misuse-in-a-handler.kav) | misuse | negative | called inside a handler |
| [fails-a-panic-in-run](fails-a-panic-in-run.kav) | fails | failure | `run` panics; later clicks still render |
| [recipes-autosave-log](recipes-autosave-log.kav) | recipes | positive | save a draft only when it changed |
| [state: effect-order](../../state/effect-order/README.md) | script | positive | children before parents |
| [state: effect-cleanup](../../state/effect-cleanup/README.md) | script | positive | cleanup with the last run's inputs |
| [perf: effect-runs](../../perf/effect-runs/README.md) | script | positive | no run when the inputs are equal |
| [fails-never-ends](fails-never-ends.kav) | fails | panic | an effect that writes a state after every render |
| n/a | stages | | nothing differs between stages |

Cleanups still waiting when the script ends run then, children first: [state: leaving-the-tree](../../state/leaving-the-tree/README.md). The stderr line of a panic (`roop: panic in use_effect at <path>: …`) is not checked: the `<path>` of a hook is not defined.
