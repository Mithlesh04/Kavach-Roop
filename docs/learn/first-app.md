---
nav_order: 1
---

# 1. Your first app

You need Kavach 1.3.0 or later: see [Installation](../install.md), which also opens a real window and builds an executable.

Make a project:

```text
kavach new counter
cd counter
```

Add Roop to the end of its `kavach.toml`:

```toml
[dependencies]
roop = { git = "https://github.com/Mithlesh04/Kavach-Roop", tag = "v0.2.0", can = ["Window", "Input", "Clock", "Clipboard"] }
```

`can` lists what Roop may do on your machine: open windows, read their keys and mouse, wait for timers, and use the clipboard. Nothing else: no files, no network.

Then put this in `src/main.kav`, in place of what is there:

<!-- program: first-app.kav -->
```kavach
use roop
use roop.{div, p, button, use_state, test_app, Do, App}

fn counter() -> roop.Node {
    const count = use_state(0)
    <div>
        <p>Count: {count.get()}</p>
        <button id="plus" on_click={() => count.update(n => n + 1)}>+1</button>
    </div>
}

fn main() {
    const app = test_app(title: "Counter", events: [Do.Click(target: "#plus"), Do.Click(target: "#plus")])
    provide App = app {
        while app.wait() {
            app.show(counter(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Count: 2

+1
```
<!-- end program -->

Run it with `kavach run`.

What happens:

- **`counter` is a component:** a function that gives a `roop.Node`. Elements are functions too: `div`, `p`, `button`.
- **A tag is a call.** `<p>Count: {count.get()}</p>` is ``p(children: [text(`Count: {count.get()}`)])``; both forms work, and mix ([API 1.6](../api/01-elements.md#16-the-html-shaped-form)). `{…}` holds any expression, and text around it becomes text on the screen. Kavach still calls tags experimental.
- **`use_state(0)` keeps a number between renders.** `count.get()` reads it; `count.update(n => n + 1)` changes it, and the app renders again.
- **The program owns the loop.** `app.wait()` gives `true` whenever something must be shown again, and `app.show(...)` shows it. `key: "root"` names the component, so its state stays its own.
- **`provide App = app { … }`** lets the hooks inside find the app.
- **`test_app` plays the two clicks** with no window. `app.text()` prints the text a person would read.

Next: [2. Components](components.md). The API behind this page: [4.1 The render loop](../api/04-state-and-hooks.md#41-the-render-loop), [4.3 `use_state`](../api/04-state-and-hooks.md#43-use_state), [9.1 The test app](../api/09-testing.md#91-the-test-app).
