# Async loading

Data loaded in a task with `use_task(inputs, work)`, shown with a `match` on `Load`: `Loading` until the task ends, then `Done(value)` or `Failed(error)`. A change of inputs starts the work again. In a test app a task finishes at the next `wait`, so its `Loading` render always comes before its result's (API 9.1); the cases print the text dump after every render. The text dump is `innerText`, so each `p` adds a blank line between itself and the block before or after it. API [4.5](../api/04-state-and-hooks.md#45-effects-and-tasks), [9.1](../api/09-testing.md#91-the-test-app).

## When the work fails, use_task gives Load.Failed with the error, and the page shows it.

```kavach
use roop
use roop.{div, p, text, use_task, Load, test_app, App}

type LoadError = Offline | NoUser(id: Int)

fn load_orders(online: Bool) -> [String] ! LoadError {
    if not online {
        fail LoadError.Offline
    }
    ["Tea", "Rice"]
}

fn orders_page() -> roop.Node {
    const orders = use_task(false, load_orders)
    match orders {
        Load.Loading => p(children: [text("Loading orders")]),
        Load.Done(names) => div(children: names.map(n => p(children: [text(n)]))),
        Load.Panicked(message) => p(children: [text(`Stopped: {message}`)]),
        Load.Failed(problem) => p(children: [text(`Could not load: {problem}`)]),
    }
}

fn main() {
    const app = test_app(title: "Orders")
    provide App = app {
        while app.wait() {
            app.show(orders_page(key: "root"))
            print(app.text())
        }
    }
}
```

It prints:

```text
Loading orders
Could not load: Offline
```

## use_task loads a user's orders in a task: the first render shows Loading, and the render after the task ends shows the orders.

```kavach
use roop
use roop.{div, p, text, use_task, Load, test_app, App}

type LoadError = Offline | NoUser(id: Int)

fn load_orders(user: Int) -> [String] ! LoadError {
    if user != 1 {
        fail LoadError.NoUser(id: user)
    }
    ["Tea", "Rice"]
}

fn orders_page() -> roop.Node {
    const orders = use_task(1, load_orders)
    match orders {
        Load.Loading => p(children: [text("Loading orders")]),
        Load.Done(names) => div(children: names.map(n => p(children: [text(n)]))),
        Load.Panicked(message) => p(children: [text(`Stopped: {message}`)]),
        Load.Failed(problem) => p(children: [text(`Could not load: {problem}`)]),
    }
}

fn main() {
    const app = test_app(title: "Orders")
    provide App = app {
        while app.wait() {
            app.show(orders_page(key: "root"))
            print(app.text())
        }
    }
}
```

It prints:

```text
Loading orders
Tea

Rice
```

## A panic inside use_task's work stays in its task and comes back as Load.Panicked with the panic's message; the app goes on.

```kavach
use roop
use roop.{div, p, text, use_task, Load, test_app, App}

type LoadError = Offline

fn load_orders(user: Int) -> [String] ! LoadError {
    if user == 0 {
        fail LoadError.Offline
    }
    panic("orders file is damaged")
}

fn orders_page() -> roop.Node {
    const orders = use_task(1, load_orders)
    match orders {
        Load.Loading => p(children: [text("Loading orders")]),
        Load.Done(names) => div(children: names.map(n => p(children: [text(n)]))),
        Load.Panicked(message) => p(children: [text(`Stopped: {message}`)]),
        Load.Failed(problem) => p(children: [text(`Could not load: {problem}`)]),
    }
}

fn main() {
    const app = test_app(title: "Orders")
    provide App = app {
        while app.wait() {
            app.show(orders_page(key: "root"))
            print(app.text())
        }
    }
}
```

It prints:

```text
Loading orders
Stopped: orders file is damaged
```

## Picking another user changes use_task's inputs, so the page shows Loading again and then that user's orders, or the error for an unknown user.

```kavach
use roop
use roop.{div, p, button, text, use_state, use_task, Load, test_app, Do, App}

type LoadError = Offline | NoUser(id: Int)

fn load_orders(user: Int) -> [String] ! LoadError {
    if user != 1 {
        fail LoadError.NoUser(id: user)
    }
    ["Tea", "Rice"]
}

fn orders_page() -> roop.Node {
    const user = use_state(1)
    const orders = use_task(user.get(), load_orders)
    const body = match orders {
        Load.Loading => p(children: [text("Loading orders")]),
        Load.Done(names) => div(children: names.map(n => p(children: [text(n)]))),
        Load.Panicked(message) => p(children: [text(`Stopped: {message}`)]),
        Load.Failed(problem) => p(children: [text(`Could not load: {problem}`)]),
    }
    div(children: [
        button(id: "next-user", on_click: () => user.update(n => n + 1), children: [text("Next user")]),
        body,
    ])
}

fn main() {
    const app = test_app(title: "Orders", events: [Do.Click(target: "#next-user")])
    provide App = app {
        while app.wait() {
            app.show(orders_page(key: "root"))
            print(app.text())
        }
    }
}
```

It prints:

```text
Next user

Loading orders
Next user

Tea

Rice
Next user

Loading orders
Next user

Could not load: NoUser(id: 2)
```

## A Try again button counts attempts; the attempt is part of use_task's inputs, so a click starts the work again, and the second attempt succeeds.

```kavach
use roop
use roop.{div, p, button, text, use_state, use_task, Load, test_app, Do, App}

type LoadError = Offline

fn load_orders(attempt: Int) -> [String] ! LoadError {
    if attempt == 1 {
        fail LoadError.Offline
    }
    ["Tea", "Rice"]
}

fn orders_page() -> roop.Node {
    const attempt = use_state(1)
    const orders = use_task(attempt.get(), load_orders)
    match orders {
        Load.Loading => p(children: [text("Loading orders")]),
        Load.Done(names) => div(children: names.map(n => p(children: [text(n)]))),
        Load.Panicked(message) => p(children: [text(`Stopped: {message}`)]),
        Load.Failed(problem) => div(children: [
            p(children: [text(`Could not load: {problem}`)]),
            button(id: "retry", on_click: () => attempt.update(n => n + 1), children: [text("Try again")]),
        ]),
    }
}

fn main() {
    const app = test_app(title: "Orders", events: [Do.Click(target: "#retry")])
    provide App = app {
        while app.wait() {
            app.show(orders_page(key: "root"))
            print(app.text())
        }
    }
}
```

It prints:

```text
Loading orders
Could not load: Offline

Try again
Loading orders
Tea

Rice
```
