# Drag and drop

A drop zone for files: `on_drop: fn([roop.Dropped])` on any element gets what is dropped, `File(path)` or `Text(value)`, and a `match` keeps the files. The paths are made up; a test app never reads them. API [6.5](../api/06-app-and-desktop.md#65-drag-and-drop), [9.2](../api/09-testing.md#92-scripted-events-do).

## A drop zone lists the files dropped on it, in the order they came, taken from on_drop's Dropped.File items.

```kavach
use roop
use roop.{div, p, text, use_state, test_app, Do, App}

fn paths_in(items: [roop.Dropped]) -> [String] {
    let paths: [String] = []
    for item in items {
        match item {
            roop.Dropped.File(path) => paths.push(path),
            roop.Dropped.Text(_) => {},
        }
    }
    paths
}

fn uploads() -> roop.Node {
    const files = use_state<[String]>([])
    div(id: "drop-zone", on_drop: items => files.update(all => all + paths_in(items)), children: [
        p(children: [text("Drop files here")]),
        div(id: "files", children: files.get().map(f => p(children: [text(f)]))),
    ])
}

fn main() {
    const app = test_app(title: "Upload", events: [
        Do.Drop(target: "#drop-zone", items: [roop.Dropped.File(path: "notes.txt"), roop.Dropped.File(path: "plan.md")]),
    ])
    provide App = app {
        while app.wait() {
            app.show(uploads(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Drop files here

notes.txt

plan.md
```

## A second drop adds its files after the first drop's, and a Remove button takes one out again.

```kavach
use roop
use roop.{div, p, span, button, text, sheet, use_state, test_app, Do, App}

const upload_styles = sheet".file { display: flex; gap: 8px }"

fn paths_in(items: [roop.Dropped]) -> [String] {
    let paths: [String] = []
    for item in items {
        match item {
            roop.Dropped.File(path) => paths.push(path),
            roop.Dropped.Text(_) => {},
        }
    }
    paths
}

fn uploads() -> roop.Node {
    const files = use_state<[String]>([])
    let rows: [roop.Node] = []
    for (i, f) in files.get().enumerate() {
        rows.push(div(class: "file", children: [
            span(children: [text(f)]),
            button(id: `remove-{i}`, label: `Remove {f}`, on_click: () => files.update(all => all.filter(x => x != f)), children: [text("Remove")]),
        ]))
    }
    div(id: "drop-zone", on_drop: items => files.update(all => all + paths_in(items)), children: [
        p(children: [text("Drop files here")]),
        div(id: "files", children: rows),
    ])
}

fn main() {
    const app = test_app(title: "Upload", styles: [upload_styles], events: [
        Do.Drop(target: "#drop-zone", items: [roop.Dropped.File(path: "notes.txt"), roop.Dropped.File(path: "plan.md")]),
        Do.Drop(target: "#drop-zone", items: [roop.Dropped.File(path: "photo.png")]),
        Do.Click(target: "#remove-1"),
    ])
    provide App = app {
        while app.wait() {
            app.show(uploads(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Drop files here

notes.txt
Remove
photo.png
Remove
```

## Dropped text is not a file, so the list keeps only the file from a drop that holds both.

```kavach
use roop
use roop.{div, p, text, use_state, test_app, Do, App}

fn paths_in(items: [roop.Dropped]) -> [String] {
    let paths: [String] = []
    for item in items {
        match item {
            roop.Dropped.File(path) => paths.push(path),
            roop.Dropped.Text(_) => {},
        }
    }
    paths
}

fn uploads() -> roop.Node {
    const files = use_state<[String]>([])
    div(id: "drop-zone", on_drop: items => files.update(all => all + paths_in(items)), children: [
        p(children: [text("Drop files here")]),
        div(id: "files", children: files.get().map(f => p(children: [text(f)]))),
    ])
}

fn main() {
    const app = test_app(title: "Upload", events: [
        Do.Drop(target: "#drop-zone", items: [roop.Dropped.Text(value: "meeting at 5"), roop.Dropped.File(path: "plan.md")]),
    ])
    provide App = app {
        while app.wait() {
            app.show(uploads(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Drop files here

plan.md
```
