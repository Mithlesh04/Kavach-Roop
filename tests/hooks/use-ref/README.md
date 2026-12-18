# roop.use_ref

`use_ref<T>(first: T) -> Ref<T>` keeps a value across renders that never causes a render. `Ref<T>` has `get() -> T` and `set(value: T)`; a `set` takes effect at once and is seen by the next `get` in the same handler. Unlike the other hooks, its `T` needn't support `==`. API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks), [4.4](../../../docs/api/04-state-and-hooks.md#44-use_ref).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-counts-without-rendering](basic-counts-without-rendering.kav) | basic | positive | three clicks counted; only the first renders, for focus |
| [forms.cases.toml](forms.cases.toml) | forms | positive, 5 rows | by position, `first:`, a type argument, a typed `const`, `roop.use_ref` |
| n/a | layout | | made by the tool from the other cases |
| n/a | inputs | | the first value's inputs are the same as `use_state`'s ([use-state inputs](../use-state/inputs.cases.toml)) |
| [types.cases.toml](types.cases.toml) | types | positive, 6 rows | `Int`, `String`, list, record, enum, optional |
| [types-a-function](types-a-function.kav) | types | positive | a function held in a ref |
| [nest-a-previous-value-hook](nest-a-previous-value-hook.kav) | nest | positive | `use_previous`, a custom hook |
| n/a | chain | | it gives a handle |
| [rules](../rules/README.md) | places | negative and positive | every place a hook is refused, and the keyed places allowed |
| [mix-ref-and-state-in-one-handler](mix-ref-and-state-in-one-handler.kav) | mix | positive | a ref sees its set at once, a state doesn't |
| [edges-many-sets-in-one-handler](edges-many-sets-in-one-handler.kav) | edges | positive | five sets, the last wins |
| [misuse-update-on-a-ref](misuse-update-on-a-ref.kav) | misuse | negative | `update` on a `Ref` |
| [edges-set-in-the-body](edges-set-in-the-body.kav) | edges | positive | a `set` in the body counts renders and causes none |
| n/a | fails | | the API names no failure: a `set` in the body is allowed (4.4) |
| [recipes-pay-once](recipes-pay-once.kav) | recipes | positive | a guard against paying twice |
| [script-shown-at-the-next-render](script-shown-at-the-next-render.kav) | script | positive | a ref set by an effect shows at the next render a state causes |
| n/a | stages | | nothing differs between stages |
