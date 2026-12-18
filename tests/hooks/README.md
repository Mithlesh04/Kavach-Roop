# hooks

The framework's six hooks, each a Kavach `hook fn`, and the rules of hooks as they apply to them. API [4.2](../../docs/api/04-state-and-hooks.md#42-hooks) to [4.5](../../docs/api/04-state-and-hooks.md#45-effects-and-tasks); Kavach spec [3.11](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/03-functions.md#311-hooks).

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [use-state](use-state/README.md) | basic to script | 34 | a value that renders again when it changes |
| [use-ref](use-ref/README.md) | basic to script | 20 | a value that lasts and never causes a render |
| [use-memo](use-memo/README.md) | basic to recipes | 26 | a value worked out again only when its inputs change |
| [use-effect](use-effect/README.md) | basic to recipes | 26 | work after a render when its inputs changed |
| [use-task](use-task/README.md) | basic to recipes | 19 | work in a task, and `Load` until it ends |
| [use-interval](use-interval/README.md) | basic to script | 19 | `run` every `ms` of the window's clock |
| [rules](rules/README.md) | places, misuse | 247 | every refused place × every hook, the keyed places allowed, `T` without `==` |

Batching, snapshots, keys, leaving the tree, effect order and cleanup, task results and provided values are in [state/](../state/README.md); counts of work that must not happen are in [perf/](../perf/README.md).

## Not covered yet

- **A panic in `compute` of `use_memo`**: it runs while rendering, so it ends the program (4.1); no case yet.
- **The `<path>` in `roop: panic in use_effect at <path>`** (and `use_interval`): a hook has no element path, so the stderr line is not checked.
- **Several interval calls in one `Wait`**: whether they make one render or one each. Cases keep one call per `Wait` where the render count shows.
- **`use_interval` whose `ms` changes between renders, or is 0 or less.**
