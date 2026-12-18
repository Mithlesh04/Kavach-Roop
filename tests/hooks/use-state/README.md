# roop.use_state

`use_state<T>(first: T) -> State<T>` keeps a value for the place it is called from, and renders again when the value changes. `State<T>` is a handle with `get`, `set` and `update`; lambdas keep copies of the handle, and every copy reaches the same state. `T` must support `==`. API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-a-counter](basic-a-counter.kav) | basic | positive | a counter clicked twice |
| [forms.cases.toml](forms.cases.toml) | forms | positive, 5 rows | by position, `first:` by name, a type argument, a typed `const`, `roop.use_state` |
| n/a | layout | | made by the tool from the other cases |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 5 rows | a literal, a prop, an expression, a function's result, a method's result |
| [types.cases.toml](types.cases.toml) | types | positive, 11 rows | `Int`, `String`, `Bool`, `Float`, list, dict, tuple, record, enum, union with fields, optional |
| [rules: misuse-no-equals](../rules/misuse-no-equals.cases.toml) | types | negative | a record holding a function as `T` is refused |
| [nest-a-custom-hook](nest-a-custom-hook.kav) | nest | positive | `use_toggle` called twice keeps two states |
| n/a | chain | | it gives a handle; its methods are in [state/](../../state/README.md) |
| [rules](../rules/README.md) | places | negative and positive | every place a hook is refused, and the keyed places allowed |
| [mix-loaded-by-an-effect](mix-loaded-by-an-effect.kav) | mix | positive | an effect writes it once after the first render |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 6 rows | empty text and list, the largest `Int`, Unicode, emoji, a value to `none` |
| [misuse-a-handle-in-arithmetic](misuse-a-handle-in-arithmetic.kav) | misuse | negative | `count + 1` on the handle |
| [misuse-a-value-of-another-type](misuse-a-value-of-another-type.kav) | misuse | negative | a `String` set on a `State<Int>` |
| [state: writes-while-rendering](../../state/writes-while-rendering/README.md) | fails | failure | a write in the component's body panics |
| [recipes-cart-quantity](recipes-cart-quantity.kav) | recipes | positive | a stepper that stops at zero |
| [script-click-then-keys](script-click-then-keys.kav) | script | positive | click, Enter, Space |
| n/a | stages | | its rules are checked when compiling and its values live while running; nothing differs between stages |

Batching, snapshot reads, keys and leaving the tree are in [state/](../../state/README.md).
