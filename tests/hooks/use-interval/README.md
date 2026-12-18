# roop.use_interval

`use_interval(ms: Int, run: fn())` calls `run` every `ms` milliseconds of the window's clock while its component is in the tree. Each call is like a handler: its writes are queued and a render follows. In a test app the clock moves only by `Do.Wait`, so `Wait(1000)` with a 300 ms interval calls `run` 3 times, in order. A panic in `run` is caught as a handler's is, and the program goes on. API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks), [4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks), [9.1](../../../docs/api/09-testing.md#91-the-test-app).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-counts-ticks](basic-counts-ticks.kav) | basic | positive | `Wait(1000)` with 300 ms: 3 ticks |
| [forms.cases.toml](forms.cases.toml) | forms | positive, 5 rows | by position, by name, a lambda in a `const`, a block lambda, `roop.use_interval` |
| n/a | layout | | made by the tool from the other cases |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 7 rows | intervals and waits: shorter, one, many in one wait, split waits, no wait |
| n/a | types | | `ms` is an `Int` and `run` takes nothing: no type parameters |
| [nest-a-custom-hook](nest-a-custom-hook.kav) | nest | positive | `use_ticks` called twice, with two steps |
| n/a | chain | | it gives nothing |
| [rules](../rules/README.md) | places | negative and positive | every place a hook is refused, and the keyed places allowed |
| [edges-a-run-that-writes-nothing](edges-a-run-that-writes-nothing.kav) | edges | positive | 4 calls that write an equal value: no render |
| [misuse-in-a-handler](misuse-in-a-handler.kav) | misuse | negative | called inside a click handler |
| [fails-a-panic-in-run](fails-a-panic-in-run.kav) | fails | failure | `run` panics; a later click still works |
| [recipes-countdown](recipes-countdown.kav) | recipes | positive | 3, 2, 1, time's up, then nothing more |
| [script-stopwatch](script-stopwatch.kav) | script | positive | ticks, then Stop leaves the ticking part out |
| n/a | stages | | nothing differs between stages |

Every script keeps one interval call per `Wait` wherever it counts renders or prints from the body, since whether several calls in one `Wait` render once or once each is not said. No `Wait` ends exactly on a tick. A changed `ms`, and `ms` of 0 or less, are left out: see the group's [README](../README.md#not-covered-yet). The stderr line of a panic is not checked: the `<path>` of a hook is not defined.
