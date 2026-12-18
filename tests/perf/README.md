# perf

Renders and work that must not happen, checked as counts, never as timings: `app.renders()`, and prints from inside `compute` and `run`. Counts are the same on every machine, so these cases are as exact as any other. API [4.1](../../docs/api/04-state-and-hooks.md#41-the-render-loop) to [4.5](../../docs/api/04-state-and-hooks.md#45-effects-and-tasks), [9.1](../../docs/api/09-testing.md#91-the-test-app).

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [memo-computes](memo-computes/README.md) | basic, edges | 7 | `use_memo` works out again only on changed inputs |
| [effect-runs](effect-runs/README.md) | edges | 6 | `use_effect` runs again only on changed inputs |
| [equal-values](equal-values/README.md) | edges | 10 | an equal value makes no render; `NaN` is never equal |
| [big-list](big-list/README.md) | edges | 2 | 10,000 rows: one render, and one more per change (`Tier: stress`) |
