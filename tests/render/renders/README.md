# roop.App.renders

`app.renders() -> Int` is how many times `show` ran. A script of N events gives at most N + 1 renders; it gives exactly N + 1 when each event changes a state. API [9.3](../../../docs/api/09-testing.md#93-dumps), [9.1](../../../docs/api/09-testing.md#91-the-test-app).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-read-inside-the-loop](basic-read-inside-the-loop.kav) | basic | positive | 0, 1, 2 before each show, 3 after the loop |
| n/a | forms | | one form: a method with no arguments |
| [inputs-n-clicks.cases.toml](inputs-n-clicks.cases.toml) | inputs | positive, 6 rows | 0 to 100 clicks give N + 1 renders |
| n/a | types, nest, chain | | it gives an `Int` |
| n/a | misuse, fails | | it can't fail and takes nothing |
| n/a | stages | | it counts while the program runs |

Events that cause no render are in [render-causes](../render-causes/README.md) and [perf](../../perf/README.md).
