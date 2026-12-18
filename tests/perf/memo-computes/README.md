# roop.behaviour.memo-computes

`use_memo` works `compute` out again only when its inputs are not `==` to those of its last render. Equality is deep (Kavach spec 1.8), so a list or tuple made afresh each render with equal items is equal. The cases count the work by printing from inside `compute`. API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-unrelated-clicks](basic-unrelated-clicks.kav) | basic | positive | 4 renders, 1 sum |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 6 rows | a constant, the count, a derived number, a `Bool`, a fresh list, a fresh tuple |
| [use-memo: edges-back-to-earlier-inputs](../../hooks/use-memo/edges-back-to-earlier-inputs.kav) | edges | positive | only the last inputs are kept |
