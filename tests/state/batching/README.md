# roop.behaviour.batching

A state's writes are queued and applied together before the next render, in the order made. `get()` gives the value at this render, and `update`'s change gets the value the writes queued before it give. So three `count.set(count.get() + 1)` in one handler add 1, and three `count.update(n => n + 1)` add 3, as in React. When the writes leave the value `==` to what it was, no render happens. API [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [5.2](../../../docs/api/05-events-and-input.md#52-the-order-events-go-in), [9.1](../../../docs/api/09-testing.md#91-the-test-app).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-three-updates](basic-three-updates.kav) | basic | positive | three updates add 3 in one render |
| [mix-writes-and-triggers.matrix.toml](mix-writes-and-triggers.matrix.toml) | mix | positive, 6 writes × 4 triggers = 24 | sets, updates and mixes; from a click, a double click, a bubbled click and an effect |
| [mix-writes-that-end-equal.matrix.toml](mix-writes-that-end-equal.matrix.toml) | mix | positive, 3 writes × 3 triggers = 9 | writes that end equal cause no render; a click still renders once for focus and hover |
| n/a | misuse, fails | | every write order compiles and runs; the React habit of expecting three sets to add 3 is shown in the matrix's `set-from-get-three-times` |

Snapshot reads are in [snapshot](../snapshot/README.md).
