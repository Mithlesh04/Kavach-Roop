# roop.use_memo

`use_memo<I, T>(inputs: I, compute: fn(I) -> T) -> T` gives `compute(inputs)`, worked out again only when `inputs` is not `==` to the inputs of its last render. `I` and `T` must support `==`. API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-a-total](basic-a-total.kav) | basic | positive | the total of a cart |
| [forms.cases.toml](forms.cases.toml) | forms | positive, 6 rows | by position, by name, a named function, a block lambda, type arguments, `roop.use_memo` |
| n/a | layout | | made by the tool from the other cases |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 5 rows | a parameter, a tuple, a record, a slice, a number |
| [types.cases.toml](types.cases.toml) | types | positive, 9 rows | `Int`, `String`, `Bool`, list, tuple, record, enum, optional with and without a value |
| [rules: misuse-no-equals](../rules/misuse-no-equals.cases.toml) | types | negative | inputs or a result holding a function are refused |
| [nest-a-custom-hook](nest-a-custom-hook.kav) | nest | positive | `use_total` called for two carts |
| n/a | chain | | it gives the plain value `compute` gives, which chains as that value does |
| [rules](../rules/README.md) | places | negative and positive | every place a hook is refused, and the keyed places allowed |
| [mix-a-filtered-list](mix-a-filtered-list.kav) | mix | positive | filtered by a state |
| [edges-back-to-earlier-inputs](edges-back-to-earlier-inputs.kav) | edges | positive | inputs changed and changed back: worked out three times |
| [misuse-in-a-handler](misuse-in-a-handler.kav) | misuse | negative | called inside a handler's lambda |
| n/a | fails | | the API doesn't say what a panic in `compute`, which runs while rendering, does |
| [recipes-cheapest-first](recipes-cheapest-first.kav) | recipes | positive | products sorted by price |
| [perf: memo-computes](../../perf/memo-computes/README.md) | script | positive | how many times `compute` runs over a script |
| n/a | stages | | nothing differs between stages |
