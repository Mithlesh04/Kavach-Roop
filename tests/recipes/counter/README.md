# recipes/counter

The smallest app with state: a count in a paragraph and buttons that change it. It shows the render loop with a keyed root (`counter(key: "root")`), `use_state`, writes through `update` and `set`, and the dumps a test prints. API [4.1](../../../docs/api/04-state-and-hooks.md#41-the-render-loop), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [9](../../../docs/api/09-testing.md).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-click-plus-twice](recipes-click-plus-twice.kav) | recipes | positive | two clicks make 2; a11y dump with focus |
| [recipes-minus-and-reset](recipes-minus-and-reset.kav) | recipes | positive | -1, +1 and Reset in one script |
| [recipes-keyboard-enter-and-space](recipes-keyboard-enter-and-space.kav) | recipes | positive | Tab, then Enter and Space press the button |
| [recipes-two-counters-keep-their-own](recipes-two-counters-keep-their-own.kav) | recipes | positive | one component called twice keeps two counts |
| [recipes-stops-at-the-limit](recipes-stops-at-the-limit.kav) | recipes | positive | a disabled button at the limit |
| [recipes-update-adds-three](recipes-update-adds-three.kav) | recipes | positive | three `update`s in one handler add 3 |

The wrong way, three `set(count.get() + 1)` adding only 1, is [habits/react/misuse-set-three-times](../../habits/react/misuse-set-three-times.kav).
