# Accordion

Questions whose answers open and close. Two ways: HTML's `details` and `summary`, which are controlled ([API answers A5](../api/01-elements.md#13-attributes-every-element-takes)): a click, Enter or Space on the `summary` calls `on_toggle(!open)`, and the details opens only when the program gives `open: true` back; or buttons with `hidden:` answers and one `use_state`, when only one answer may be open. API [1.3](../api/01-elements.md#13-attributes-every-element-takes), [4.3](../api/04-state-and-hooks.md#43-use_state), [8.3](../api/08-accessibility.md#83-what-is-left-out).

## A second click on the open question closes its answer, so no answer is left in the a11y tree.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

type Section {
    title: String
    body: String
}

const sections = [Section(title: "Shipping", body: "Ships in 2 days"), Section(title: "Returns", body: "Free for 30 days")]

fn faq() -> roop.Node {
    const open = use_state(-1)
    let parts: [roop.Node] = []
    for (i, s) in sections.enumerate() {
        parts.push(button(id: `question-{i}`, on_click: () => open.update(o => if o == i { -1 } else { i }), children: [text(s.title)]))
        parts.push(div(id: `answer-{i}`, hidden: open.get() != i, children: [p(children: [text(s.body)])]))
    }
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Help", events: [Do.Click(target: "#question-0"), Do.Click(target: "#question-0")])
    provide App = app {
        while app.wait() {
            app.show(faq(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Help"
  button "Shipping" focused
  button "Returns"
```

## A summary is in the Tab order; Enter on it calls on_toggle(true), then a second Enter on_toggle(false), so it opens and closes again.

```kavach
use roop
use roop.{div, details, summary, p, text, sheet, use_state, test_app, Do, App}

const faq_styles = sheet"summary { list-style: none }"

fn question(id: String, title: String, answer: String) -> roop.Node {
    const open = use_state(false)
    details(id: id, open: open.get(), on_toggle: now_open => open.set(now_open), children: [
        summary(children: [text(title)]),
        p(children: [text(answer)]),
    ])
}

fn faq() -> roop.Node {
    div(children: [
        question("shipping", "Shipping", "Ships in 2 days"),
        question("returns", "Returns", "Free for 30 days"),
    ])
}

fn main() {
    const app = test_app(title: "Help", styles: [faq_styles], events: [Do.Tab, Do.Key(key: "Enter"), Do.Key(key: "Enter")])
    provide App = app {
        while app.wait() {
            app.show(faq(key: "root"))
        }
    }
    print(app.text())
    print(app.focused())
}
```

It prints:

```text
Shipping
Returns
body > div > details#shipping > summary
```

## Each question keeps its own open state, so clicking both summaries leaves both open.

```kavach
use roop
use roop.{div, details, summary, p, text, sheet, use_state, test_app, Do, App}

const faq_styles = sheet"summary { list-style: none }"

fn question(id: String, title: String, answer: String) -> roop.Node {
    const open = use_state(false)
    details(id: id, open: open.get(), on_toggle: now_open => open.set(now_open), children: [
        summary(children: [text(title)]),
        p(children: [text(answer)]),
    ])
}

fn faq() -> roop.Node {
    div(children: [
        question("shipping", "Shipping", "Ships in 2 days"),
        question("returns", "Returns", "Free for 30 days"),
    ])
}

fn main() {
    const app = test_app(title: "Help", styles: [faq_styles], events: [Do.Click(target: "#shipping summary"), Do.Click(target: "#returns summary")])
    provide App = app {
        while app.wait() {
            app.show(faq(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Shipping

Ships in 2 days

Returns

Free for 30 days
```

## Two controlled details, closed at first; a click on the first summary calls on_toggle(true), the program gives open back, and it opens.

```kavach
use roop
use roop.{div, details, summary, p, text, sheet, use_state, test_app, Do, App}

const faq_styles = sheet"summary { list-style: none }"

fn question(id: String, title: String, answer: String) -> roop.Node {
    const open = use_state(false)
    details(id: id, open: open.get(), on_toggle: now_open => open.set(now_open), children: [
        summary(children: [text(title)]),
        p(children: [text(answer)]),
    ])
}

fn faq() -> roop.Node {
    div(children: [
        question("shipping", "Shipping", "Ships in 2 days"),
        question("returns", "Returns", "Free for 30 days"),
    ])
}

fn main() {
    const app = test_app(title: "Help", styles: [faq_styles], events: [Do.Click(target: "#shipping summary")])
    provide App = app {
        while app.wait() {
            app.show(faq(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Shipping

Ships in 2 days

Returns
```

## details is controlled, as React's inputs are: with open always false, a click calls on_toggle(true) but the answer stays closed.

```kavach
use roop
use roop.{details, summary, p, text, sheet, test_app, Do}

const faq_styles = sheet"summary { list-style: none }"

fn shipping() -> roop.Node {
    details(id: "shipping", open: false, on_toggle: now_open => print(`asked to open: {now_open}`), children: [
        summary(children: [text("Shipping")]),
        p(children: [text("Ships in 2 days")]),
    ])
}

fn main() {
    const app = test_app(title: "Help", styles: [faq_styles], events: [Do.Click(target: "#shipping summary")])
    while app.wait() {
        app.show(shipping())
    }
    print(app.text())
}
```

It prints:

```text
asked to open: true
Shipping
```

## The questions come from data with a for inside the list literal; each button says expanded while its answer shows, and an if leaves closed answers out.

```kavach
use roop
use roop.{div, p, button, fragment, text, use_state, test_app, Do, App}

type Section {
    title: String
    body: String
}

const sections = [Section(title: "Shipping", body: "Ships in 2 days"), Section(title: "Returns", body: "Free for 30 days")]

fn faq() -> roop.Node {
    const open = use_state(-1)
    div(children: [
        for (i, s) in sections.enumerate() {
            fragment(children: [
                button(id: `question-{i}`, expanded: open.get() == i, on_click: () => open.update(o => if o == i { -1 } else { i }), children: [text(s.title)]),
                if open.get() == i { p(id: `answer-{i}`, children: [text(s.body)]) },
            ])
        },
    ])
}

fn main() {
    const app = test_app(title: "Help", events: [Do.Click(target: "#question-0"), Do.Click(target: "#question-1")])
    provide App = app {
        while app.wait() {
            app.show(faq(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Help"
  button "Shipping"
  button "Returns" focused expanded
  paragraph
    text "Free for 30 days"
```

## An accordion of buttons and hidden answers that keeps one answer open: opening Returns closes Shipping.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

type Section {
    title: String
    body: String
}

const sections = [Section(title: "Shipping", body: "Ships in 2 days"), Section(title: "Returns", body: "Free for 30 days")]

fn faq() -> roop.Node {
    const open = use_state(-1)
    let parts: [roop.Node] = []
    for (i, s) in sections.enumerate() {
        parts.push(button(id: `question-{i}`, on_click: () => open.update(o => if o == i { -1 } else { i }), children: [text(s.title)]))
        parts.push(div(id: `answer-{i}`, hidden: open.get() != i, children: [p(children: [text(s.body)])]))
    }
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Help", events: [Do.Click(target: "#question-0"), Do.Click(target: "#question-1")])
    provide App = app {
        while app.wait() {
            app.show(faq(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Help"
  button "Shipping"
  button "Returns" focused
  paragraph
    text "Free for 30 days"
```
