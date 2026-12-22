# Stopwatch

Timers: `use_interval(ms, run)`, a hook, calls `run` every `ms` milliseconds of the window's clock while its component is in the tree. Each call is like a handler: its writes are queued and one render follows. In a test app the clock moves only by `Do.Wait`, so a `Wait(3000)` with a 1000 ms interval calls `run` three times, in order. To stop a timer, leave its component out of the tree. API [4.2](../api/04-state-and-hooks.md#42-hooks), [4.7](../api/04-state-and-hooks.md#47-leaving-the-tree), [9.1](../api/09-testing.md#91-the-test-app).

## A stopwatch: Start puts a ticker component in the tree, whose use_interval adds a second every 1000 ms of the clock; Stop takes it out, so later waits add nothing.

```kavach
use roop
use roop.{div, p, button, text, nothing, use_state, use_interval, test_app, Do, App}

fn ticker(seconds: roop.State<Int>) -> roop.Node {
    use_interval(1000, () => seconds.update(s => s + 1))
    nothing()
}

fn stopwatch() -> roop.Node {
    const seconds = use_state(0)
    const running = use_state(false)
    div(children: [
        p(id: "time", children: [text(`Time: {seconds.get()} s`)]),
        button(id: "toggle", on_click: () => running.update(r => not r), children: [text(if running.get() { "Stop" } else { "Start" })]),
        if running.get() { ticker(seconds, key: "ticker") },
    ])
}

fn main() {
    const app = test_app(title: "Stopwatch", events: [Do.Click(target: "#toggle"), Do.Wait(ms: 3000), Do.Click(target: "#toggle"), Do.Wait(ms: 2000)])
    provide App = app {
        while app.wait() {
            app.show(stopwatch(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Time: 3 s

Start
```

## A tea timer counts down from 5 with use_interval; each run is like a handler and renders once, and at 0 the writes change nothing, so no more renders happen.

```kavach
use roop
use roop.{p, text, use_state, use_interval, test_app, Do, App}

fn tea_timer() -> roop.Node {
    const left = use_state(5)
    use_interval(1000, () => left.update(n => if n > 0 { n - 1 } else { 0 }))
    p(id: "left", children: [text(if left.get() == 0 { "Tea is ready" } else { `{left.get()} s left` })])
}

fn main() {
    const app = test_app(title: "Tea timer", events: [Do.Wait(ms: 8000)])
    provide App = app {
        while app.wait() {
            app.show(tea_timer(key: "root"))
        }
    }
    print(app.text())
    print(`renders {app.renders()}`)
}
```

It prints:

```text
Tea is ready
renders 6
```
