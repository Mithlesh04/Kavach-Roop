# recipes/async-loading

Data loaded in a task with `use_task(inputs, work)`, shown with a `match` on `Load`: `Loading` until the task ends, then `Done(value)` or `Failed(error)`. A change of inputs starts the work again. In a test app a task finishes at the next `wait`, so its `Loading` render always comes before its result's (API 9.1); the cases print the text dump after every render. The text dump is `innerText`, so each `p` adds a blank line between itself and the block before or after it. API [4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks), [9.1](../../../docs/api/09-testing.md#91-the-test-app).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-loading-then-done](recipes-loading-then-done.kav) | recipes | positive | Loading, then the orders |
| [recipes-failed-shows-the-error](recipes-failed-shows-the-error.kav) | recipes | positive | Loading, then the error |
| [recipes-reload-when-input-changes](recipes-reload-when-input-changes.kav) | recipes | positive | another user: Loading again, then that result |
| [recipes-retry-after-failure](recipes-retry-after-failure.kav) | recipes | positive | Try again starts the work again |
| [recipes-panic-becomes-panicked](recipes-panic-becomes-panicked.kav) | recipes | positive | a panic in the work comes back as `Load.Panicked` |

Every `match` on `Load` covers its four variants, `Panicked(message)` included, or it doesn't compile (Kavach spec 4.3).
