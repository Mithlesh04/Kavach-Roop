# roop.behaviour.effect-runs

`use_effect` runs after the first render of its id, then only after renders whose inputs are not `==` to its last run's. Equality is deep, so inputs made afresh each render with equal contents don't run it. The cases count the runs by printing from `run`. API [4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks).

| Case | Category | Check | About |
|---|---|---|---|
| [edges.cases.toml](edges.cases.toml) | edges | positive, 6 rows | a constant, the count, a derived number, a `Bool`, a fresh list, a fresh tuple |
| [use-effect: recipes-autosave-log](../../hooks/use-effect/recipes-autosave-log.kav) | recipes | positive | no save after a click that changed only the font size |
| [state/effect-cleanup: edges-equal-inputs-keep-it](../../state/effect-cleanup/edges-equal-inputs-keep-it.kav) | edges | positive | equal inputs run neither the effect nor its cleanup |
