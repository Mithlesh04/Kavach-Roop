# roop.behaviour.task-results

`use_task` gives `Load.Loading` until its task ends, then `Load.Done(value: value)`, `Load.Failed(error: error)` or `Load.Panicked(message: message)`, and the task's end causes a render. A panic inside the work is contained by its task (Kavach spec 5.6) and becomes `Load.Panicked` with the panic's message. When the inputs change, the render that sees them gives `Loading` again, and an older task's result is dropped. In a test app the next `wait` finishes every task, so the `Loading` render always comes first; with `finish_tasks: false` tasks end only on `Do.FinishTasks`. API [4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks), [9.1](../../../docs/api/09-testing.md#91-the-test-app).

| Case | Category | Check | About |
|---|---|---|---|
| [script-loading-then-done](script-loading-then-done.kav) | script | positive | render 0 shows `Loading`, render 1 the total |
| [script-a-stale-result-is-dropped](script-a-stale-result-is-dropped.kav) | script | positive | the order changes while its task runs: `Loading` again, then only the new total |
| [fails-the-work-fails](fails-the-work-fails.kav) | fails | failure | the work's error as `Failed` |
| [fails-a-panic-becomes-panicked](fails-a-panic-becomes-panicked.kav) | fails | failure | a panic in the work as `Panicked` with its message |
| [use-task: mix-two-tasks-one-render](../../hooks/use-task/mix-two-tasks-one-render.kav) | mix | positive | two tasks end in one `wait` |
