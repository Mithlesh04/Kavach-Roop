---
nav_order: 2
---

# 2. Components

A component is a plain function that gives a `roop.Node`. Its parameters are its props, so the compiler checks every value you pass.

<!-- program: components.kav -->
```kavach
use roop
use roop.{button, h2, li, ul, div, use_state, test_app, Do, App}

/// One row of the basket. A component is a function that gives a `Node`.
fn row(name: String, remove: fn()) -> roop.Node {
    <li>{name} <button id={`remove-{name.lower()}`} on_click={remove}>Remove</button></li>
}

/// The basket keeps its items in a state, and gives each row a way to remove itself.
fn basket(title: String) -> roop.Node {
    const items = use_state(["Soda", "Muffin", "Tea"])
    <div>
        <h2>{title}: {items.get().len()}</h2>
        <ul>
            {for name in items.get() { <row name={name} remove={() => items.update(all => all.filter(x => x != name))} /> }}
        </ul>
    </div>
}

fn main() {
    const app = test_app(events: [Do.Click(target: "#remove-muffin")])
    provide App = app {
        while app.wait() {
            app.show(basket(title: "Basket", key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Basket: 2
Soda Remove
Tea Remove
```
<!-- end program -->

- **Values go down as attributes.** `<row name={name} remove={…} />` is the call `row(name: name, remove: …)`: a component is written as a tag by its function's name, in `snake_case`.
- **Handlers go down as functions.** `() => items.update(...)` removes this row's item. `update` gets the newest list, so two quick clicks never lose one.
- **Lists are `for` inside a hole,** one row a round. Each row is a plain call, as it holds no state. A component in a list that has its own state needs a `key:`, so it keeps that state when the list changes ([4.6 Lists and keys](../api/04-state-and-hooks.md#46-lists-and-keys)).
- **`basket` calls a hook,** so it is called with a `key:` too.

Next: [3. Styles](styles.md). The API: [1.5 Components](../api/01-elements.md#15-components), [4.3 `use_state`](../api/04-state-and-hooks.md#43-use_state).
