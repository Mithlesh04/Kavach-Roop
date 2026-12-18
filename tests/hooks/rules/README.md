# The rules of hooks, for the framework's hooks

Every `use_` function is a `hook fn`, so Kavach's rules of hooks apply to it as written (Kavach spec [3.11](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/03-functions.md#311-hooks)): no call under `if`, `match`, a loop, a lambda, `spawn`, after an early `return`, `try` or `fail`, on the right of `and`, `or` or `??`, in a `catch` handler, a contract, an `example` or a parameter's default. A call with a key may be in the branch, loop, `catch` and after-exit places, never in a lambda, `spawn`, contract, `example` or default. Each refused place is a compile error with the code `wrong-place` (13.6). API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks).

The matrices cross every place with every hook. In each one the component `cart_view` already calls `use_state` in its straight-line code, so it is a hook and its root call's key is right, and the marked line is the only mistake.

| Case | Category | Check | About |
|---|---|---|---|
| [places-refused.matrix.toml](places-refused.matrix.toml) | places | negative, 17 places × 6 hooks = 102 | `if`, `else`, `if let`, `match` arm, `for`, `while`, a list literal's `for` and `if`, lambda, `spawn`, after `return`, `try` and `fail`, `catch` handler; lambda and `spawn` with a key |
| [places-refused-values.matrix.toml](places-refused-values.matrix.toml) | places | negative, 11 places × 4 hooks = 44 | right of `and`, `or`, `??`; a `while` condition; `require`, `ensure`, `example`, a parameter's default, with and without a key |
| [places-keyed.matrix.toml](places-keyed.matrix.toml) | places | positive, 12 places × 6 hooks = 72 | with a key: the branch, loop, list literal `for` and `if`, after-exit and `catch` places compile and run |
| [places-allowed-values.matrix.toml](places-allowed-values.matrix.toml) | places | positive, 6 places × 4 hooks = 24 | without a key: an `if`'s condition, a `match`'s value, a `for`'s list; with a key: the right of `and`, `or`, `??` |
| [misuse-no-equals.cases.toml](misuse-no-equals.cases.toml) | misuse | negative, 5 rows | a record holding a function as the value of `use_state`, the inputs or result of `use_memo`, the inputs of `use_effect` and `use_task` |

`use_effect` and `use_interval` give nothing, so they have no place in the two `values` matrices. `use_ref` takes a function as its value: [use-ref/types-a-function](../use-ref/types-a-function.kav).

The root call without a key, a key on a stateless root and a key that isn't an `Int` or a `String` are in [render/root-call](../../render/root-call/README.md). Kavach's own conformance tests cover the same rules for a hook a program declares ([Kavach tests/usage/syntax/hooks](https://github.com/Mithlesh04/kavach/blob/main/tests/usage/syntax/hooks/README.md)).
