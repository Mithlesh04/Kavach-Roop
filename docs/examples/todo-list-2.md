# Todo list, part 2

The classic list app: a field and an Add button, rows with a checkbox and a Delete button, filters, and a count of what is left. It shows a list of records in `use_state`, `update` with `map`, `filter` and `with`, Enter handled by `on_key`, rows made with `map` (stateless) or with a `for` loop and `key:` (rows that keep state), and a sheet that lays rows out with flex. API [1.4](../api/01-elements.md#14-children), [4.3](../api/04-state-and-hooks.md#43-use_state), [4.6](../api/04-state-and-hooks.md#46-lists-and-keys), [5.3](../api/05-events-and-input.md#53-form-controls).

## Each row keeps its own starred state, called once per task with the task's id as its key, so deleting the row above keeps the star on its row.

```kavach
use roop
use roop.{ul, li, span, button, text, sheet, use_state, test_app, Do, App}

type Todo {
    id: Int
    title: String
}

const todo_styles = sheet"ul { list-style: none; padding: 0 } li { display: flex; gap: 8px }"

fn todo_row(item: Todo, todos: roop.State<[Todo]>) -> roop.Node {
    const starred = use_state(false)
    li(id: `todo-{item.id}`, children: [
        span(children: [text(item.title)]),
        button(
            id: `star-{item.id}`,
            label: `Star {item.title}`,
            on_click: () => starred.update(s => not s),
            children: [text(if starred.get() { "Starred" } else { "Star" })],
        ),
        button(
            id: `delete-{item.id}`,
            label: `Delete {item.title}`,
            on_click: () => todos.update(items => items.filter(t => t.id != item.id)),
            children: [text("Delete")],
        ),
    ])
}

fn todo_app() -> roop.Node {
    const todos = use_state([Todo(id: 1, title: "Milk"), Todo(id: 2, title: "Bread"), Todo(id: 3, title: "Eggs")])
    let rows: [roop.Node] = []
    for item in todos.get() {
        rows.push(todo_row(item, todos, key: item.id))
    }
    ul(children: rows)
}

fn main() {
    const app = test_app(title: "Todos", styles: [todo_styles], events: [Do.Click(target: "#star-2"), Do.Click(target: "#delete-1")])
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
Starred
Delete
Eggs
Star
Delete
```

## Ticking a task's checkbox marks it done, and its Delete button takes it out; the count of tasks left follows.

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
        button(
            id: `delete-{item.id}`,
            label: `Delete {item.title}`,
            on_click: () => todos.update(items => items.filter(t => t.id != item.id)),
            children: [text("Delete")],
        ),
    ])
}

fn todo_app() -> roop.Node {
    const todos = use_state([Todo(id: 1, title: "Milk"), Todo(id: 2, title: "Bread"), Todo(id: 3, title: "Eggs")])
    div(children: [
        ul(children: todos.get().map(item => todo_row(item, todos))),
        p(id: "left", children: [text(`{todos.get().count(t => not t.done)} left`)]),
    ])
}

fn main() {
    const app = test_app(title: "Todos", styles: [todo_styles], events: [Do.Click(target: "#done-2"), Do.Click(target: "#delete-1")])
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
Delete
Eggs
Delete

1 left
```
