# roop.App.show

`app.show(node: roop.Node)` lays the node out, draws it and shows it, as the only child of the window's `body`. It is called once per render: a second call before the next `wait` panics with `show was called twice for one render`, and a call before the first `wait` with `show was called before wait`. A pass with no `show` keeps the last picture and drops no state. API [4.1](../../../docs/api/04-state-and-hooks.md#41-the-render-loop).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-shows-the-node](basic-shows-the-node.kav) | basic | positive | a heading and a paragraph, as text |
| n/a | forms | | one form: a method of `App` |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 4 rows | an element, a component's result, a fragment, `nothing()` |
| n/a | types | | it takes only `roop.Node` |
| n/a | nest, chain | | it gives nothing |
| n/a | places | | it belongs in the render loop ([wait](../wait/README.md)) |
| [misuse-a-string](misuse-a-string.kav) | misuse | negative | a `String` given for a node |
| [fails-twice-in-one-render](fails-twice-in-one-render.kav) | fails | failure | two calls before the next `wait` |
| [fails-before-the-first-wait](fails-before-the-first-wait.kav) | fails | failure | a call before the first `wait` |
| [edges-a-pass-without-show](edges-a-pass-without-show.kav) | edges | positive | a pass with no `show`: the last picture stays |
| n/a | recipes | | every recipe shows its root with it |
| n/a | stages | | it runs only while the program runs |

The stateful root (`show(counter(key: "root"))`) is in [root-call](../root-call/README.md).
