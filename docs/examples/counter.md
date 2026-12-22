# Counter

The smallest app with state: a count in a paragraph and buttons that change it. It shows the render loop with a keyed root (`counter(key: "root")`), `use_state`, writes through `update` and `set`, and the dumps a test prints. API [4.1](../api/04-state-and-hooks.md#41-the-render-loop), [4.3](../api/04-state-and-hooks.md#43-use_state), [9](../api/09-testing.md).

## A counter shows its count in a paragraph; two clicks on +1 make it 2, and the clicked button keeps focus.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

fn counter() -> roop.Node {
    const count = use_state(0)
    div(children: [
        p(id: "shown", children: [text(`Count: {count.get()}`)]),
        button(id: "plus", on_click: () => count.update(n => n + 1), children: [text("+1")]),
    ])
}

fn main() {
    const app = test_app(title: "Counter", events: [Do.Click(target: "#plus"), Do.Click(target: "#plus")])
    provide App = app {
        while app.wait() {
            app.show(counter(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Counter"
  paragraph
    text "Count: 2"
  button "+1" focused
```

## With no mouse: Tab reaches the +1 button, then Enter and Space each press it, as on the web.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

fn counter() -> roop.Node {
    const count = use_state(0)
    div(children: [
        p(children: [text(`Count: {count.get()}`)]),
        button(id: "plus", on_click: () => count.update(n => n + 1), children: [text("+1")]),
    ])
}

fn main() {
    const app = test_app(title: "Counter", events: [Do.Tab, Do.Key(key: "Enter"), Do.Key(key: " ")])
    provide App = app {
        while app.wait() {
            app.show(counter(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Counter"
  paragraph
    text "Count: 2"
  button "+1" focused
```

## A counter with -1, +1 and Reset buttons; three ups, one down, a reset and one more up leave it at 1.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

fn counter() -> roop.Node {
    const count = use_state(0)
    div(children: [
        p(children: [text(`Count: {count.get()}`)]),
        div(children: [
            button(id: "minus", on_click: () => count.update(n => n - 1), children: [text("-1")]),
            button(id: "plus", on_click: () => count.update(n => n + 1), children: [text("+1")]),
            button(id: "reset", on_click: () => count.set(0), children: [text("Reset")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Counter", events: [
        Do.Click(target: "#plus"),
        Do.Click(target: "#plus"),
        Do.Click(target: "#plus"),
        Do.Click(target: "#minus"),
        Do.Click(target: "#reset"),
        Do.Click(target: "#plus"),
    ])
    provide App = app {
        while app.wait() {
            app.show(counter(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Counter"
  paragraph
    text "Count: 1"
  button "-1"
  button "+1" focused
  button "Reset"
```

## A counter disables its button at 3, with a note; the button loses focus, and the fourth click reaches no handler, so the count stays 3.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

const most = 3

fn counter() -> roop.Node {
    const count = use_state(0)
    let parts = [p(children: [text(`Count: {count.get()}`)])]
    if count.get() == most {
        parts.push(p(children: [text("That is the most")]))
    }
    parts.push(button(id: "plus", disabled: count.get() == most, on_click: () => count.update(n => n + 1), children: [text("+1")]))
    div(children: parts)
}

fn main() {
    const app = test_app(events: [Do.Click(target: "#plus"), Do.Click(target: "#plus"), Do.Click(target: "#plus"), Do.Click(target: "#plus")])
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
Count: 3

That is the most

+1
```

## One counter component called twice in one list keeps two counts, as each call place has its own state.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

fn counter(name: String) -> roop.Node {
    const count = use_state(0)
    div(children: [
        p(children: [text(`{name}: {count.get()}`)]),
        button(id: `{name.lower()}-plus`, on_click: () => count.update(n => n + 1), children: [text(`Add {name}`)]),
    ])
}

fn drinks() -> roop.Node {
    div(children: [counter("Tea"), counter("Coffee")])
}

fn main() {
    const app = test_app(title: "Drinks", events: [Do.Click(target: "#tea-plus"), Do.Click(target: "#tea-plus"), Do.Click(target: "#coffee-plus")])
    provide App = app {
        while app.wait() {
            app.show(drinks(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Drinks"
  paragraph
    text "Tea: 2"
  button "Add Tea"
  paragraph
    text "Coffee: 1"
  button "Add Coffee" focused
```

## A +3 button calls update three times in one handler; each change sees the one before, so one click adds 3.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

fn counter() -> roop.Node {
    const count = use_state(0)
    const add_three = () => {
        count.update(n => n + 1)
        count.update(n => n + 1)
        count.update(n => n + 1)
    }
    div(children: [
        p(children: [text(`Count: {count.get()}`)]),
        button(id: "plus-three", on_click: add_three, children: [text("+3")]),
    ])
}

fn main() {
    const app = test_app(title: "Counter", events: [Do.Click(target: "#plus-three")])
    provide App = app {
        while app.wait() {
            app.show(counter(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Counter"
  paragraph
    text "Count: 3"
  button "+3" focused
```
