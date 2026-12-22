# Tabs

Tabs: a row of buttons and one panel per tab, with the chosen index in `use_state`. Two ways to show the chosen panel, with different results for state inside panels: render every panel and hide the others with `hidden:` (their state stays), or build only the chosen one (the others leave the tree and their state is dropped, API 4.7). API [1.3](../api/01-elements.md#13-attributes-every-element-takes), [4.7](../api/04-state-and-hooks.md#47-leaving-the-tree), [5.4](../api/05-events-and-input.md#54-focus-and-the-keyboard), [8.3](../api/08-accessibility.md#83-what-is-left-out).

## ArrowRight on the tab row picks the next tab and moves focus to it with roop.focus, wrapping after the last.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

const names = ["Profile", "Billing"]
const bodies = ["Name: Anna", "Plan: Pro"]

fn account_tabs() -> roop.Node {
    const active = use_state(0)
    let tabs: [roop.Node] = []
    for (i, name) in names.enumerate() {
        tabs.push(button(id: `tab-{i}`, on_click: () => active.set(i), children: [text(name)]))
    }
    const on_key = (press: roop.KeyPress) => {
        if press.key == "ArrowRight" {
            const next = (active.get() + 1) % names.len()
            active.set(next)
            const _ = roop.focus(`tab-{next}`)
            press.stop()
            press.prevent()
        }
    }
    div(children: [
        div(id: "tabs", on_key: on_key, children: tabs),
        p(id: "panel", children: [text(bodies[active.get()])]),
    ])
}

fn main() {
    const app = test_app(title: "Account", events: [Do.Click(target: "#tab-0"), Do.Key(key: "ArrowRight"), Do.Key(key: "ArrowRight")])
    provide App = app {
        while app.wait() {
            app.show(account_tabs(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Account"
  button "Profile" focused
  button "Billing"
  paragraph
    text "Name: Anna"
```

## Before any click, the first tab's panel is the one shown, and the hidden panels take no lines in the text dump.

```kavach
use roop
use roop.{div, p, button, text, sheet, use_state, test_app, App}

const tab_styles = sheet".tabs { display: flex; gap: 4px } .tab { padding: 4px 8px } .active { font-weight: bold }"

fn tab_button(index: Int, name: String, active: roop.State<Int>) -> roop.Node {
    button(
        id: `tab-{index}`,
        class: if active.get() == index { "tab active" } else { "tab" },
        on_click: () => active.set(index),
        children: [text(name)],
    )
}

fn account_tabs() -> roop.Node {
    const active = use_state(0)
    div(children: [
        div(class: "tabs", children: [
            tab_button(0, "Profile", active),
            tab_button(1, "Billing", active),
            tab_button(2, "Security", active),
        ]),
        div(id: "panel-0", hidden: active.get() != 0, children: [p(children: [text("Name: Anna")])]),
        div(id: "panel-1", hidden: active.get() != 1, children: [p(children: [text("Plan: Pro")])]),
        div(id: "panel-2", hidden: active.get() != 2, children: [p(children: [text("Two-step: on")])]),
    ])
}

fn main() {
    const app = test_app(title: "Account", styles: [tab_styles])
    provide App = app {
        while app.wait() {
            app.show(account_tabs(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Profile
Billing
Security

Name: Anna
```

## A panel that is only hidden is still rendered, so the checkbox state inside it is still there when its tab comes back.

```kavach
use roop
use roop.{InputKind, div, p, button, input, text, use_state, test_app, Do, App}

fn security_panel(shown: Bool) -> roop.Node {
    const two_step = use_state(false)
    div(id: "panel-1", hidden: not shown, children: [
        input(id: "two-step", kind: InputKind.Checkbox, label: "Two-step sign-in", checked: two_step.get(), on_change: change => two_step.set(change.checked)),
    ])
}

fn account_tabs() -> roop.Node {
    const active = use_state(0)
    div(children: [
        div(id: "tabs", children: [
            button(id: "tab-0", on_click: () => active.set(0), children: [text("Profile")]),
            button(id: "tab-1", on_click: () => active.set(1), children: [text("Security")]),
        ]),
        div(id: "panel-0", hidden: active.get() != 0, children: [p(children: [text("Name: Anna")])]),
        security_panel(active.get() == 1),
    ])
}

fn main() {
    const app = test_app(title: "Account", events: [
        Do.Click(target: "#tab-1"),
        Do.Click(target: "#two-step"),
        Do.Click(target: "#tab-0"),
        Do.Click(target: "#tab-1"),
    ])
    provide App = app {
        while app.wait() {
            app.show(account_tabs(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Account"
  button "Profile"
  button "Security" focused
  checkbox "Two-step sign-in" checked
```

## A panel built only while its tab is chosen leaves the tree when another tab is picked, so its checkbox starts unticked again.

```kavach
use roop
use roop.{InputKind, div, p, button, input, text, use_state, test_app, Do, App}

fn security_panel() -> roop.Node {
    const two_step = use_state(false)
    div(id: "panel-1", children: [
        input(id: "two-step", kind: InputKind.Checkbox, label: "Two-step sign-in", checked: two_step.get(), on_change: change => two_step.set(change.checked)),
    ])
}

fn account_tabs() -> roop.Node {
    const active = use_state(0)
    const panel = if active.get() == 1 {
        security_panel(key: "security")
    } else {
        p(id: "panel-0", children: [text("Name: Anna")])
    }
    div(children: [
        div(id: "tabs", children: [
            button(id: "tab-0", on_click: () => active.set(0), children: [text("Profile")]),
            button(id: "tab-1", on_click: () => active.set(1), children: [text("Security")]),
        ]),
        panel,
    ])
}

fn main() {
    const app = test_app(title: "Account", events: [
        Do.Click(target: "#tab-1"),
        Do.Click(target: "#two-step"),
        Do.Click(target: "#tab-0"),
        Do.Click(target: "#tab-1"),
    ])
    provide App = app {
        while app.wait() {
            app.show(account_tabs(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Account"
  button "Profile"
  button "Security" focused
  checkbox "Two-step sign-in"
```

## Three tab buttons over three panels; every panel is rendered, and those not chosen are hidden, so only the chosen one reaches the a11y tree.

```kavach
use roop
use roop.{div, p, button, text, sheet, use_state, test_app, Do, App}

const tab_styles = sheet".tabs { display: flex; gap: 4px } .tab { padding: 4px 8px } .active { font-weight: bold }"

fn tab_button(index: Int, name: String, active: roop.State<Int>) -> roop.Node {
    button(
        id: `tab-{index}`,
        class: if active.get() == index { "tab active" } else { "tab" },
        on_click: () => active.set(index),
        children: [text(name)],
    )
}

fn account_tabs() -> roop.Node {
    const active = use_state(0)
    div(children: [
        div(class: "tabs", children: [
            tab_button(0, "Profile", active),
            tab_button(1, "Billing", active),
            tab_button(2, "Security", active),
        ]),
        div(id: "panel-0", hidden: active.get() != 0, children: [p(children: [text("Name: Anna")])]),
        div(id: "panel-1", hidden: active.get() != 1, children: [p(children: [text("Plan: Pro")])]),
        div(id: "panel-2", hidden: active.get() != 2, children: [p(children: [text("Two-step: on")])]),
    ])
}

fn main() {
    const app = test_app(title: "Account", styles: [tab_styles], events: [Do.Click(target: "#tab-1")])
    provide App = app {
        while app.wait() {
            app.show(account_tabs(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Account"
  button "Profile"
  button "Billing" focused
  button "Security"
  paragraph
    text "Plan: Pro"
```

## Tabs a screen reader understands: a tablist of buttons with role Tab, the chosen one selected, and a named tabpanel; the buttons come from a for in the list literal.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, Role, App}

const names = ["Profile", "Billing"]
const bodies = ["Name: Anna", "Plan: Pro"]

fn account_tabs() -> roop.Node {
    const active = use_state(0)
    div(children: [
        div(id: "tabs", role: Role.Tablist, children: [
            for (i, name) in names.enumerate() {
                button(id: `tab-{i}`, role: Role.Tab, selected: active.get() == i, on_click: () => active.set(i), children: [text(name)])
            },
        ]),
        div(id: "panel", role: Role.Tabpanel, label: names[active.get()], children: [p(children: [text(bodies[active.get()])])]),
    ])
}

fn main() {
    const app = test_app(title: "Account", events: [Do.Click(target: "#tab-1")])
    provide App = app {
        while app.wait() {
            app.show(account_tabs(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Account"
  tablist
    tab "Profile"
    tab "Billing" focused selected
  tabpanel "Billing"
    paragraph
      text "Plan: Pro"
```
