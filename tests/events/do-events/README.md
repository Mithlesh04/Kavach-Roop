# roop.Do

The scripted events a test app plays ([API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do)). A target is a selector naming the first element that matches, in tree order; a pointer event lands on the centre of its border box. These cases check which handlers each event calls on each kind of element, and the panic when a target matches nothing. The text-editing events (`Paste`, `Compose`, `Shortcut`) are in the [input](../../input/README.md) group; `Tab` and `ShiftTab` in [focus](../../focus/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [events-pointer.matrix.toml](events-pointer.matrix.toml) | events | positive, 176 combinations | 8 pointer events × 22 elements: click, double click, menu and wheel handlers |
| [events-focus-and-keys.matrix.toml](events-focus-and-keys.matrix.toml) | events | positive, 56 combinations | 8 focus and key events × 7 focusable elements |
| [fails-missing-target.cases.toml](fails-missing-target.cases.toml) | fails | failure, 19 rows | every targeted event, and selectors that match nothing |
