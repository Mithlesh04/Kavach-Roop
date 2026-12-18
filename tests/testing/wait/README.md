# roop.App.wait in a test app

In a test app, the first `wait` gives `true`. Each later call runs the last render's effects and finishes the tasks `use_task` started; applies the queued writes and gives `true` if a render is needed; otherwise plays the next scripted event and goes back to the first step; and gives `false` when no event is left and nothing is pending ([API 9.1](../../../docs/api/09-testing.md#91-the-test-app)). So events that change nothing give no render, and a task's `Loading` render comes before its `Done` render. With `finish_tasks: false`, tasks end only on `Do.FinishTasks`. A `show` before the first `wait`, or twice for one render, is a panic ([API 4.1](../../../docs/api/04-state-and-hooks.md#41-the-render-loop)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-one-render-without-events](basic-one-render-without-events.kav) | basic | positive | `true` once, then `false` |
| [inputs-renders-per-script.cases.toml](inputs-renders-per-script.cases.toml) | inputs | positive, 9 rows | renders for clicks, clicks that change nothing, `Wait`, `Resize` |
| [script-loading-before-done](script-loading-before-done.kav) | script | positive | `Loading`, then `Done` |
| [script-finish-tasks-by-hand.cases.toml](script-finish-tasks-by-hand.cases.toml) | script | positive, 3 rows | `finish_tasks: false` and `Do.FinishTasks`; inputs changed while a task runs |
| [script-effect-write-renders-again](script-effect-write-renders-again.kav) | script | positive | an effect's write renders again |
| [edges-wait-moves-a-transition.cases.toml](edges-wait-moves-a-transition.cases.toml) | edges | positive, 6 rows | the clock moves only on `Do.Wait`; a transition still running when events run out doesn't keep `wait` going |
| [fails-show-before-wait](fails-show-before-wait.kav) | fails | failure | `show was called before wait` |
| [fails-show-twice](fails-show-twice.kav) | fails | failure | `show was called twice for one render` |
