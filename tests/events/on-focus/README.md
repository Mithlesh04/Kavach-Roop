# roop.handler.on_focus

`on_focus: fn(Bool)` is called with `true` when the element gains focus and `false` when it loses it ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers)). It does not bubble, as the DOM's `focus` event: a parent's `on_focus` doesn't hear its child's focus. How focus moves is in [API 5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard) and the [focus](../../focus/README.md) group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-gain-and-lose](basic-gain-and-lose.kav) | basic | positive | `true`, then `false` |
| [inputs-ways-focus-moves.cases.toml](inputs-ways-focus-moves.cases.toml) | inputs | positive, 12 rows | Focus, Blur, Tab, Shift+Tab and their wrapping, clicks and keys |
| [edges-does-not-bubble](edges-does-not-bubble.kav) | edges | positive | a parent's `on_focus` is not called |
| [misuse-takes-no-flag](misuse-takes-no-flag.kav) | misuse | negative | a handler that takes a `String` |
