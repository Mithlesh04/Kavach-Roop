# state

How state behaves across renders: batching, snapshot reads, writes during a render, first values, keys and lists, call places, leaving the tree, effect order and cleanup, task results, and provided values. API [4.3](../../docs/api/04-state-and-hooks.md#43-use_state) to [4.8](../../docs/api/04-state-and-hooks.md#48-provided-values), and [9.1](../../docs/api/09-testing.md#91-the-test-app) for the order a test app's `wait` does things in.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [batching](batching/README.md) | basic, mix | 34 | writes applied together; `set` from `get` versus `update` |
| [snapshot](snapshot/README.md) | basic, edges, mix | 3 | `get()` gives the value at this render |
| [writes-while-rendering](writes-while-rendering/README.md) | fails | 5 | a write in a component's body panics |
| [first-value](first-value/README.md) | basic, edges | 2 | `first` is used once, though worked out each render |
| [keys](keys/README.md) | script, forms, edges, misuse | 14 | keyed rows keep their state as the list changes, built by a `for` loop or a list literal's `for` |
| [call-places](call-places/README.md) | basic, nest | 2 | each call place has its own state |
| [leaving-the-tree](leaving-the-tree/README.md) | basic, edges, script | 3 | state dropped, cleanup run, a fresh start on return; cleanups when the script ends |
| [effect-order](effect-order/README.md) | basic, edges | 2 | children before parents |
| [effect-cleanup](effect-cleanup/README.md) | basic, edges | 2 | cleanup with the last run's inputs |
| [task-results](task-results/README.md) | script, fails | 4 | `Loading`, then `Done`, `Failed` or `Panicked`; a stale result dropped |
| [provided-values](provided-values/README.md) | basic, nest, edges, mix | 4 | `provide` as React's context |

What is left out, and why, is in the [hooks group's README](../hooks/README.md#not-covered-yet).
