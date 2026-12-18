# roop.handler.on_pointer

`on_pointer: fn(roop.Pointer)` is called for every pointer event over the element: down, up, move, enter and leave ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers)). `Pointer { kind: roop.PointerKind, button: Int, x: Float, y: Float, ctrl, shift, alt, meta: Bool }`; `x` and `y` are in the element's own CSS pixels. One scripted pointer step moves the pointer from where it was (at the start, outside the window) to the target's centre, with enter events on the way in and leave events on the way out, then presses and releases.

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-what-reaches-it.cases.toml](inputs-what-reaches-it.cases.toml) | inputs | positive, 8 rows | pointer steps call it; keys, Tab and focus don't |
| [inputs-path-of-a-click](inputs-path-of-a-click.kav) | inputs | positive | Enter, Move, Down, Up, then Leave when the pointer goes elsewhere |
| [misuse-point-instead-of-pointer](misuse-point-instead-of-pointer.kav) | misuse | negative | a handler that takes a `roop.Point` |
