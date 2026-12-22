# Todo list, part 1

The classic list app: a field and an Add button, rows with a checkbox and a Delete button, filters, and a count of what is left. It shows a list of records in `use_state`, `update` with `map`, `filter` and `with`, Enter handled by `on_key`, rows made with `map` (stateless) or with a `for` loop and `key:` (rows that keep state), and a sheet that lays rows out with flex. API [1.4](../api/01-elements.md#14-children), [4.3](../api/04-state-and-hooks.md#43-use_state), [4.6](../api/04-state-and-hooks.md#46-lists-and-keys), [5.3](../api/05-events-and-input.md#53-form-controls).

## The Add button adds the typed task with the spaces around it trimmed off.

```kavach
use roop
use roop.{div, ul, li, span, input, button, p, text, sheet, use_state, test_app, Do, App}

type Todo {
    id: Int
    title: String
    done: Bool = false
}

const todo_styles = sheet".new { display: flex; gap: 8px } ul { list-style: none; padding: 0 } li { display: flex; gap: 8px }"

fn todo_row(item: Todo, todos: roop.State<[Todo]>) -> roop.Node {
    li(id: `todo-{item.id}`, children: [
        span(children: [text(item.title)]),
        button(
            id: `delete-{item.id}`,
            label: `Delete {item.title}`,
            on_click: () => todos.update(items => items.filter(t => t.id != item.id)),
            children: [text("Delete")],
        ),
    ])
}

fn todo_app() -> roop.Node {
    const todos = use_state([Todo(id: 1, title: "Milk")])
    const draft = use_state("")
    const next_id = use_state(2)
    const add = () => {
        const title = draft.get().trim()
        if title.is_empty() {
            return
        }
        todos.update(items => items + [Todo(id: next_id.get(), title: title)])
        next_id.update(n => n + 1)
        draft.set("")
    }
    div(children: [
        div(class: "new", children: [
            input(id: "new-todo", label: "New task", value: draft.get(), on_input: v => draft.set(v)),
            button(id: "add", on_click: add, children: [text("Add")]),
        ]),
        ul(children: todos.get().map(item => todo_row(item, todos))),
        p(id: "left", children: [text(`{todos.get().count(t => not t.done)} left`)]),
    ])
}

fn main() {
    const app = test_app(title: "Todos", styles: [todo_styles], events: [Do.Type(target: "#new-todo", text: "  Eggs  "), Do.Click(target: "#add")])
    provide App = app {
        while app.wait() {
            app.show(todo_app(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Add
Milk
Delete
Eggs
Delete

2 left
```

## A todo list adds the typed task when Enter is pressed in the field, then clears the field.

```kavach
use roop
use roop.{InputKind, div, ul, li, span, input, button, p, text, sheet, use_state, test_app, Do, App}

type Todo {
    id: Int
    title: String
    done: Bool = false
}

const todo_styles = sheet".new { display: flex; gap: 8px } ul { list-style: none; padding: 0 } li { display: flex; gap: 8px }"

fn todo_row(item: Todo, todos: roop.State<[Todo]>) -> roop.Node {
    li(id: `todo-{item.id}`, children: [
        input(
            id: `done-{item.id}`,
            kind: InputKind.Checkbox,
            label: item.title,
            checked: item.done,
            on_change: change => todos.update(items => items.map(t => if t.id == item.id { t with { done: change.checked } } else { t })),
        ),
        span(children: [text(item.title)]),
        button(
            id: `delete-{item.id}`,
            label: `Delete {item.title}`,
            on_click: () => todos.update(items => items.filter(t => t.id != item.id)),
            children: [text("Delete")],
        ),
    ])
}

fn todo_app() -> roop.Node {
    const todos = use_state([Todo(id: 1, title: "Milk"), Todo(id: 2, title: "Bread")])
    const draft = use_state("")
    const next_id = use_state(3)
    const add = () => {
        const title = draft.get().trim()
        if title.is_empty() {
            return
        }
        todos.update(items => items + [Todo(id: next_id.get(), title: title)])
        next_id.update(n => n + 1)
        draft.set("")
    }
    div(children: [
        div(class: "new", children: [
            input(
                id: "new-todo",
                label: "New task",
                value: draft.get(),
                on_input: v => draft.set(v),
                on_key: press => {
                    if press.key == "Enter" {
                        add()
                        press.stop()
                        press.prevent()
                        return
                    }
                },
            ),
            button(id: "add", on_click: add, children: [text("Add")]),
        ]),
        ul(children: todos.get().map(item => todo_row(item, todos))),
        p(id: "left", children: [text(`{todos.get().count(t => not t.done)} left`)]),
    ])
}

fn main() {
    const app = test_app(title: "Todos", styles: [todo_styles], events: [Do.Type(target: "#new-todo", text: "Eggs"), Do.Key(key: "Enter")])
    provide App = app {
        while app.wait() {
            app.show(todo_app(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Add
Milk
Delete
Bread
Delete
Eggs
Delete

3 left
```

## A Clear done button takes every finished task out at once, with one update.

```kavach
use roop
use roop.{InputKind, div, ul, li, span, input, button, p, text, sheet, use_state, test_app, Do, App}

type Todo {
    id: Int
    title: String
    done: Bool = false
}

const todo_styles = sheet"ul { list-style: none; padding: 0 } li { display: flex; gap: 8px }"

fn todo_row(item: Todo, todos: roop.State<[Todo]>) -> roop.Node {
    li(id: `todo-{item.id}`, children: [
        input(
            id: `done-{item.id}`,
            kind: InputKind.Checkbox,
            label: item.title,
            checked: item.done,
            on_change: change => todos.update(items => items.map(t => if t.id == item.id { t with { done: change.checked } } else { t })),
        ),
        span(children: [text(item.title)]),
    ])
}

fn todo_app() -> roop.Node {
    const todos = use_state([Todo(id: 1, title: "Milk"), Todo(id: 2, title: "Bread"), Todo(id: 3, title: "Eggs")])
    div(children: [
        ul(children: todos.get().map(item => todo_row(item, todos))),
        button(id: "clear", on_click: () => todos.update(items => items.filter(t => not t.done)), children: [text("Clear done")]),
        p(id: "left", children: [text(`{todos.get().count(t => not t.done)} left`)]),
    ])
}

fn main() {
    const app = test_app(title: "Todos", styles: [todo_styles], events: [Do.Click(target: "#done-1"), Do.Click(target: "#done-3"), Do.Click(target: "#clear")])
    provide App = app {
        while app.wait() {
            app.show(todo_app(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Bread
Clear done

1 left
```

## Enter and Add with an empty field change no state, so the list stays as it was.

```kavach
use roop
use roop.{div, ul, li, span, input, button, p, text, sheet, use_state, test_app, Do, App}

type Todo {
    id: Int
    title: String
    done: Bool = false
}

const todo_styles = sheet".new { display: flex; gap: 8px } ul { list-style: none; padding: 0 } li { display: flex; gap: 8px }"

fn todo_row(item: Todo, todos: roop.State<[Todo]>) -> roop.Node {
    li(id: `todo-{item.id}`, children: [
        span(children: [text(item.title)]),
        button(
            id: `delete-{item.id}`,
            label: `Delete {item.title}`,
            on_click: () => todos.update(items => items.filter(t => t.id != item.id)),
            children: [text("Delete")],
        ),
    ])
}

fn todo_app() -> roop.Node {
    const todos = use_state([Todo(id: 1, title: "Milk")])
    const draft = use_state("")
    const next_id = use_state(2)
    const add = () => {
        const title = draft.get().trim()
        if title.is_empty() {
            return
        }
        todos.update(items => items + [Todo(id: next_id.get(), title: title)])
        next_id.update(n => n + 1)
        draft.set("")
    }
    div(children: [
        div(class: "new", children: [
            input(
                id: "new-todo",
                label: "New task",
                value: draft.get(),
                on_input: v => draft.set(v),
                on_key: press => {
                    if press.key == "Enter" {
                        add()
                        press.stop()
                        press.prevent()
                        return
                    }
                },
            ),
            button(id: "add", on_click: add, children: [text("Add")]),
        ]),
        ul(children: todos.get().map(item => todo_row(item, todos))),
        p(id: "left", children: [text(`{todos.get().count(t => not t.done)} left`)]),
    ])
}

fn main() {
    const app = test_app(title: "Todos", styles: [todo_styles], events: [Do.Focus(target: "#new-todo"), Do.Key(key: "Enter"), Do.Click(target: "#add")])
    provide App = app {
        while app.wait() {
            app.show(todo_app(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Add
Milk
Delete

1 left
```

## Filter buttons show all tasks, only active ones or only done ones; the text dump is printed after each render.

```kavach
use roop
use roop.{InputKind, div, ul, li, span, input, button, text, sheet, use_state, test_app, Do, App}

type Todo {
    id: Int
    title: String
    done: Bool = false
}

type Filter = All | Active | Done

const todo_styles = sheet"ul { list-style: none; padding: 0 } li { display: flex; gap: 8px } .filters { display: flex; gap: 8px }"

fn todo_row(item: Todo, todos: roop.State<[Todo]>) -> roop.Node {
    li(id: `todo-{item.id}`, children: [
        input(
            id: `done-{item.id}`,
            kind: InputKind.Checkbox,
            label: item.title,
            checked: item.done,
            on_change: change => todos.update(items => items.map(t => if t.id == item.id { t with { done: change.checked } } else { t })),
        ),
        span(children: [text(item.title)]),
    ])
}

fn todo_app() -> roop.Node {
    const todos = use_state([Todo(id: 1, title: "Milk"), Todo(id: 2, title: "Bread")])
    const filter = use_state(Filter.All)
    const shown = match filter.get() {
        Filter.All => todos.get(),
        Filter.Active => todos.get().filter(t => not t.done),
        Filter.Done => todos.get().filter(t => t.done),
    }
    div(children: [
        ul(children: shown.map(item => todo_row(item, todos))),
        div(class: "filters", children: [
            button(id: "show-all", on_click: () => filter.set(Filter.All), children: [text("All")]),
            button(id: "show-active", on_click: () => filter.set(Filter.Active), children: [text("Active")]),
            button(id: "show-done", on_click: () => filter.set(Filter.Done), children: [text("Done")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Todos", styles: [todo_styles], events: [Do.Click(target: "#done-1"), Do.Click(target: "#show-done"), Do.Click(target: "#show-active")])
    provide App = app {
        while app.wait() {
            app.show(todo_app(key: "root"))
            print(app.text())
        }
    }
}
```

It prints:

```text
Milk
Bread
All
Active
Done
Milk
Bread
All
Active
Done
Milk
All
Active
Done
Bread
All
Active
Done
```

More: [Todo list, part 2](todo-list-2.md).
