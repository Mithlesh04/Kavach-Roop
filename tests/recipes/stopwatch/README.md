# recipes/stopwatch

Timers: `use_interval(ms, run)`, a hook, calls `run` every `ms` milliseconds of the window's clock while its component is in the tree. Each call is like a handler: its writes are queued and one render follows. In a test app the clock moves only by `Do.Wait`, so a `Wait(3000)` with a 1000 ms interval calls `run` three times, in order. To stop a timer, leave its component out of the tree. API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks), [4.7](../../../docs/api/04-state-and-hooks.md#47-leaving-the-tree), [9.1](../../../docs/api/09-testing.md#91-the-test-app).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-ticks-while-running](recipes-ticks-while-running.kav) | recipes | positive | Start, 3 s, Stop, 2 s more: the time stays 3 s; a keyed hook under an `if` in the list literal |
| [recipes-timer-counts-down](recipes-timer-counts-down.kav) | recipes | positive | 5 to 0, one render per tick, none once nothing changes |
