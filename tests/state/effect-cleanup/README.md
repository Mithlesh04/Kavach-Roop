# roop.behaviour.effect-cleanup

`use_effect(inputs, run, cleanup: …)`: before `run` runs again, and when its component leaves the tree, the last run's `cleanup` runs with that run's inputs. A render whose inputs are equal runs neither. API [4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks), [4.7](../../../docs/api/04-state-and-hooks.md#47-leaving-the-tree).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-cleanup-gets-the-last-inputs](basic-cleanup-gets-the-last-inputs.kav) | basic | positive | join and leave a chat room, then close it |
| [edges-equal-inputs-keep-it](edges-equal-inputs-keep-it.kav) | edges | positive | renders with equal inputs keep the effect running |
| [leaving-the-tree: basic-cleanup-when-it-leaves](../leaving-the-tree/basic-cleanup-when-it-leaves.kav) | basic | positive | the cleanup when a component leaves |
| n/a | misuse, fails | | a cleanup is optional; the API names no failure |

Every case ends with the component that has a cleanup out of the tree, as the API doesn't say whether a test app's last `wait` runs the cleanups still pending.
