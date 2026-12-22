# Infinite list

A feed that grows by a page of rows per Load more click, inside a scrolling box. The rows are stateless, so each is told apart by its `id`. A reset sheet (`* { margin: 0; padding: 0; border: 0 }`) makes each row exactly one Ahem line, 16 px, so row `i` starts at `16 * i` and boxes can be checked with `app.box`. API [3.4](../api/03-layout-and-text.md#34-the-test-font), [4.6](../api/04-state-and-hooks.md#46-lists-and-keys), [9.3](../api/09-testing.md#93-dumps).

## A feed that loads 50 more posts per Load more click: after 99 clicks it holds 5000 rows, each 16 px high, in 100 renders.

```kavach
use roop
use roop.{div, button, text, sheet, use_state, test_app, Do, App}

const feed_styles = sheet"* { margin: 0; padding: 0; border: 0 } #feed { height: 260px; overflow: auto }"

fn feed() -> roop.Node {
    const pages = use_state(1)
    let rows: [roop.Node] = []
    for i in 0..pages.get() * 50 {
        rows.push(div(id: `row-{i}`, children: [text(`Post {i + 1}`)]))
    }
    div(children: [
        div(id: "feed", children: rows),
        button(id: "more", on_click: () => pages.update(n => n + 1), children: [text("Load more")]),
    ])
}

fn main() {
    let events: [Do] = []
    for _ in 0..99 {
        events.push(Do.Click(target: "#more"))
    }
    const app = test_app(title: "Feed", styles: [feed_styles], events: events)
    provide App = app {
        while app.wait() {
            app.show(feed(key: "root"))
        }
    }
    print(app.box("#row-4999").y)
    print(app.box("#more").y)
    print(app.renders())
}
```

It prints:

```text
79984.0
260.0
100
```

## Scrolling the feed past its end stops at the bottom (800 px of rows in a 260 px box), and loading more rows below keeps the scroll where it was.

```kavach
use roop
use roop.{div, button, text, sheet, use_state, test_app, Do, App}

const feed_styles = sheet"* { margin: 0; padding: 0; border: 0 } #feed { height: 260px; overflow: auto }"

fn feed() -> roop.Node {
    const pages = use_state(1)
    let rows: [roop.Node] = []
    for i in 0..pages.get() * 50 {
        rows.push(div(id: `row-{i}`, children: [text(`Post {i + 1}`)]))
    }
    div(children: [
        div(id: "feed", children: rows),
        button(id: "more", on_click: () => pages.update(n => n + 1), children: [text("Load more")]),
    ])
}

fn main() {
    const app = test_app(title: "Feed", styles: [feed_styles], events: [Do.Scroll(target: "#feed", dx: 0.0, dy: 1000.0), Do.Click(target: "#more")])
    provide App = app {
        while app.wait() {
            app.show(feed(key: "root"))
            print(app.box("#row-0").y)
        }
    }
}
```

It prints:

```text
0.0
-540.0
-540.0
```
