# roop.handler.on_wheel

`on_wheel: fn(roop.Wheel)` is called when the wheel or touchpad scrolls over the element ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers)); `Do.Scroll` plays it ([API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do)). `Wheel { dx: Float, dy: Float, ctrl, shift, alt, meta: Bool }`. How many wheel events one `Scroll` makes, and how its distance is split among them, are not in the API yet, so the cases only check whether it was called.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-what-reaches-it.cases.toml](inputs-what-reaches-it.cases.toml) | inputs | positive, 7 rows | scrolls over it and its child call it; clicks, keys and other elements don't |
| [misuse-takes-a-number](misuse-takes-a-number.kav) | misuse | negative | a handler that takes a `Float` |
