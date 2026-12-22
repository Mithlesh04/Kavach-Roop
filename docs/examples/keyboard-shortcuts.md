# Keyboard shortcuts

Shortcuts belong to menu items: `menu_item(label:, shortcut: "Ctrl+S", on_click:)` in a `menu_bar` that is a child of the root. The same handler runs whether the person picks the item or presses its keys (`Ctrl` is Cmd on macOS), a disabled item calls nothing, and a checked item shows a state. API [6.3](../api/06-app-and-desktop.md#63-menus-and-the-tray), [9.2](../api/09-testing.md#92-scripted-events-do).

## A checked menu item for word wrap flips a state; an effect with the state as its input prints it after the first render and after each change.

```kavach
use roop
use roop.{div, p, menu_bar, menu, menu_item, text, use_state, use_effect, test_app, Do, App}

fn editor() -> roop.Node {
    const wrap = use_state(false)
    use_effect(wrap.get(), is_on => print(`word wrap {is_on}`))
    div(children: [
        menu_bar(children: [
            menu(label: "View", children: [
                menu_item(label: "Word wrap", shortcut: "Alt+Z", checked: wrap.get(), on_click: () => wrap.update(w => not w)),
            ]),
        ]),
        p(children: [text("Draft")]),
    ])
}

fn main() {
    const app = test_app(title: "Notes", events: [Do.Menu(path: "View/Word wrap")])
    provide App = app {
        while app.wait() {
            app.show(editor(key: "root"))
        }
    }
}
```

It prints:

```text
word wrap false
word wrap true
```

## Save is disabled while nothing has changed, so Ctrl+S calls nothing; after an edit it saves.

```kavach
use roop
use roop.{div, button, menu_bar, menu, menu_item, text, use_state, test_app, Do, App}

fn editor() -> roop.Node {
    const changed = use_state(false)
    div(children: [
        menu_bar(children: [
            menu(label: "File", children: [
                menu_item(label: "Save", shortcut: "Ctrl+S", disabled: not changed.get(), on_click: () => print("saved notes.txt")),
            ]),
        ]),
        button(id: "edit", on_click: () => changed.set(true), children: [text("Add a line")]),
    ])
}

fn main() {
    const app = test_app(title: "Notes", events: [Do.Shortcut(keys: "Ctrl+S"), Do.Click(target: "#edit"), Do.Shortcut(keys: "Ctrl+S")])
    provide App = app {
        while app.wait() {
            app.show(editor(key: "root"))
        }
    }
}
```

It prints:

```text
saved notes.txt
```

## Picking File/New from the menu and pressing its shortcut call the same handler, in the order they happen.

```kavach
use roop
use roop.{div, p, menu_bar, menu, menu_item, text, test_app, Do}

fn editor() -> roop.Node {
    div(children: [
        menu_bar(children: [
            menu(label: "File", children: [
                menu_item(label: "New", shortcut: "Ctrl+N", on_click: () => print("new note")),
                menu_item(label: "Save", shortcut: "Ctrl+S", on_click: () => print("saved notes.txt")),
            ]),
        ]),
        p(children: [text("Draft")]),
    ])
}

fn main() {
    const app = test_app(title: "Notes", events: [Do.Menu(path: "File/New"), Do.Shortcut(keys: "Ctrl+S"), Do.Shortcut(keys: "Ctrl+N")])
    while app.wait() {
        app.show(editor())
    }
}
```

It prints:

```text
new note
saved notes.txt
new note
```

## A menu item with the shortcut Ctrl+S runs its on_click when the keys are pressed, with no menu opened.

```kavach
use roop
use roop.{div, p, menu_bar, menu, menu_item, text, test_app, Do}

fn editor() -> roop.Node {
    div(children: [
        menu_bar(children: [
            menu(label: "File", children: [
                menu_item(label: "New", shortcut: "Ctrl+N", on_click: () => print("new note")),
                menu_item(label: "Save", shortcut: "Ctrl+S", on_click: () => print("saved notes.txt")),
            ]),
        ]),
        p(children: [text("Draft")]),
    ])
}

fn main() {
    const app = test_app(title: "Notes", events: [Do.Shortcut(keys: "Ctrl+S")])
    while app.wait() {
        app.show(editor())
    }
}
```

It prints:

```text
saved notes.txt
```
