# Modal dialog

A confirm dialog, two ways. As a modal `window` element: putting it in the tree opens it, leaving it out closes it, and its close button calls `on_close`, which writes the state that leaves it out; `app.windows()` lists the open windows' titles, the main one first ([API 6.2](../api/06-app-and-desktop.md#62-more-windows-the-window-element)). Or drawn inside the window with the `dialog` element, which is controlled: it shows while `open` is `true`, `modal: true` shows it as `showModal()` does, and Escape calls `on_close`. API [9.3](../api/09-testing.md#93-dumps).

## Cancel in the confirm window closes it and keeps every note.

```kavach
use roop
use roop.{div, p, button, window, text, use_state, test_app, Do, App}

fn notes_app() -> roop.Node {
    const notes = use_state(["Groceries", "Call Liam"])
    const asking = use_state(false)
    const confirm = () => {
        notes.update(all => all[1:])
        asking.set(false)
    }
    let parts: [roop.Node] = notes.get().map(n => p(children: [text(n)]))
    parts.push(button(id: "delete", on_click: () => asking.set(true), children: [text("Delete first")]))
    if asking.get() {
        parts.push(window(title: "Delete note?", width: 240, height: 120, modal: true, on_close: () => asking.set(false), children: [
            div(children: [
                p(children: [text("Delete it for good?")]),
                button(id: "confirm", on_click: confirm, children: [text("Delete")]),
                button(id: "cancel", on_click: () => asking.set(false), children: [text("Cancel")]),
            ]),
        ]))
    }
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Notes", events: [Do.Click(target: "#delete"), Do.Click(target: "#cancel")])
    provide App = app {
        while app.wait() {
            app.show(notes_app(key: "root"))
        }
    }
    print(app.windows())
    print(app.text())
}
```

It prints:

```text
["Notes"]
Groceries

Call Liam

Delete first
```

## The window's own close button calls on_close; the window stays open until the next render leaves it out.

```kavach
use roop
use roop.{div, p, button, window, text, use_state, test_app, Do, App}

fn notes_app() -> roop.Node {
    const asking = use_state(false)
    let parts = [
        p(children: [text("Groceries")]),
        button(id: "delete", on_click: () => asking.set(true), children: [text("Delete first")]),
    ]
    if asking.get() {
        parts.push(window(title: "Delete note?", width: 240, height: 120, modal: true, on_close: () => asking.set(false), children: [
            p(children: [text("Delete it for good?")]),
        ]))
    }
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Notes", events: [Do.Click(target: "#delete"), Do.CloseWindow(title: "Delete note?")])
    provide App = app {
        while app.wait() {
            app.show(notes_app(key: "root"))
            print(app.windows())
        }
    }
    print(app.renders())
}
```

It prints:

```text
["Notes"]
["Notes", "Delete note?"]
["Notes"]
3
```

## Delete first opens a modal window asking to confirm; Delete in it removes the note and leaves the window out, which closes it.

```kavach
use roop
use roop.{div, p, button, window, text, use_state, test_app, Do, App}

fn notes_app() -> roop.Node {
    const notes = use_state(["Groceries", "Call Liam"])
    const asking = use_state(false)
    const confirm = () => {
        notes.update(all => all[1:])
        asking.set(false)
    }
    let parts: [roop.Node] = notes.get().map(n => p(children: [text(n)]))
    parts.push(button(id: "delete", on_click: () => asking.set(true), children: [text("Delete first")]))
    if asking.get() {
        parts.push(window(title: "Delete note?", width: 240, height: 120, modal: true, on_close: () => asking.set(false), children: [
            div(children: [
                p(children: [text("Delete it for good?")]),
                button(id: "confirm", on_click: confirm, children: [text("Delete")]),
                button(id: "cancel", on_click: () => asking.set(false), children: [text("Cancel")]),
            ]),
        ]))
    }
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Notes", events: [Do.Click(target: "#delete"), Do.Click(target: "#confirm")])
    provide App = app {
        while app.wait() {
            app.show(notes_app(key: "root"))
            print(app.windows())
        }
    }
    print(app.text())
}
```

It prints:

```text
["Notes"]
["Notes", "Delete note?"]
["Notes"]
Call Liam

Delete first
```

## A confirm dialog drawn inside the window with the dialog element: it shows while open is true, Escape calls on_close, and Delete in it removes the note.

```kavach
use roop
use roop.{div, p, button, dialog, text, use_state, test_app, Do, App}

fn notes_app() -> roop.Node {
    const notes = use_state(["Groceries", "Call Liam"])
    const asking = use_state(false)
    const confirm = () => {
        notes.update(all => all[1:])
        asking.set(false)
    }
    const close = () => {
        print("dialog closed")
        asking.set(false)
    }
    div(children: [
        for n in notes.get() { p(children: [text(n)]) },
        button(id: "delete", on_click: () => asking.set(true), children: [text("Delete first")]),
        dialog(id: "confirm-dialog", open: asking.get(), modal: true, label: "Delete note?", on_close: close, children: [
            p(children: [text("Delete it for good?")]),
            button(id: "confirm", on_click: confirm, children: [text("Delete")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Notes", events: [Do.Click(target: "#delete"), Do.Key(key: "Escape"), Do.Click(target: "#delete"), Do.Click(target: "#confirm")])
    provide App = app {
        while app.wait() {
            app.show(notes_app(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
dialog closed
Call Liam

Delete first
```
