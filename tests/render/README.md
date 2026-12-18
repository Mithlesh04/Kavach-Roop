# render

The render loop: `app.wait()`, `app.show(node)`, the root call and what makes a new render happen. API [4.1](../../docs/api/04-state-and-hooks.md#41-the-render-loop) and, for how a test app's `wait` steps through a script, [9.1](../../docs/api/09-testing.md#91-the-test-app).

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [wait](wait/README.md) | basic, edges, places, fails, script | 5 | `wait` gives `true` once, then once per needed render, then `false` when the script runs out |
| [show](show/README.md) | basic, inputs, edges, misuse, fails | 9 | `show` draws the node it is given, once per render |
| [root-call](root-call/README.md) | basic, forms, edges, misuse | 11 | a stateful root needs `key:`, a stateless one takes none |
| [render-causes](render-causes/README.md) | basic, edges, mix, script | 12 | what makes a render happen and what doesn't |
| [renders](renders/README.md) | basic, inputs | 7 | `app.renders()` counts the times `show` ran |

## Not covered yet

- A style sheet changed with `app.set_styles` (2.3, 4.1): the API doesn't say where a program may call it (a handler keeps a copy of `app`).
- Whether a pointer event that only moves the pointer onto an element (a click on one with no handler and no `:hover` rule) needs a render: 9.1 says a change of what `:hover` matches needs one; the cases avoid it.
