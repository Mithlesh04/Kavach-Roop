# Search filter

A search box that filters a list as the person types: a controlled `input(kind: InputKind.Search)` whose `on_input` writes the query, and a list worked out from it on every render (or kept by `use_memo`). The box is named with `label:`, so the a11y dump calls it a `searchbox` with that name and its value. API [4.2](../api/04-state-and-hooks.md#42-hooks), [5.3](../api/05-events-and-input.md#53-form-controls), [9.3](../api/09-testing.md#93-dumps).

## Two Backspaces turn "man" into "m", and the list grows back to every fruit with an m.

```kavach
use roop
use roop.{InputKind, div, p, input, text, use_state, test_app, Do, App}

const fruits = ["Apple", "Banana", "Cherry", "Lemon", "Mango", "Melon"]

fn fruit_search() -> roop.Node {
    const query = use_state("")
    const needle = query.get().lower()
    const shown = fruits.filter(f => f.lower().contains(needle))
    div(children: [
        input(id: "search", kind: InputKind.Search, label: "Search fruit", value: query.get(), on_input: v => query.set(v)),
        div(id: "results", children: shown.map(f => p(children: [text(f)]))),
    ])
}

fn main() {
    const app = test_app(title: "Fruit", events: [Do.Type(target: "#search", text: "man"), Do.Key(key: "Backspace"), Do.Key(key: "Backspace")])
    provide App = app {
        while app.wait() {
            app.show(fruit_search(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Fruit"
  searchbox "Search fruit" focused value="m"
  paragraph
    text "Lemon"
  paragraph
    text "Mango"
  paragraph
    text "Melon"
```

## A search box filters a list of fruit on every key press, through on_input, ignoring case.

```kavach
use roop
use roop.{InputKind, div, p, input, text, use_state, test_app, Do, App}

const fruits = ["Apple", "Banana", "Cherry", "Lemon", "Mango", "Melon"]

fn fruit_search() -> roop.Node {
    const query = use_state("")
    const needle = query.get().lower()
    const shown = fruits.filter(f => f.lower().contains(needle))
    div(children: [
        input(id: "search", kind: InputKind.Search, label: "Search fruit", value: query.get(), on_input: v => query.set(v)),
        div(id: "results", children: shown.map(f => p(children: [text(f)]))),
    ])
}

fn main() {
    const app = test_app(title: "Fruit", events: [Do.Type(target: "#search", text: "an")])
    provide App = app {
        while app.wait() {
            app.show(fruit_search(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Fruit"
  searchbox "Search fruit" focused value="an"
  paragraph
    text "Banana"
  paragraph
    text "Mango"
```

## use_memo keeps the filtered list and works it out again only when the query changes, so a click elsewhere doesn't filter again.

```kavach
use roop
use roop.{InputKind, div, p, input, button, text, use_state, use_memo, test_app, Do, App}

const fruits = ["Apple", "Banana", "Cherry", "Lemon", "Mango", "Melon"]

fn matching(query: String) -> [String] {
    print(`filtering for "{query}"`)
    fruits.filter(f => f.lower().contains(query.lower()))
}

fn fruit_search() -> roop.Node {
    const query = use_state("")
    const clicks = use_state(0)
    const shown = use_memo(query.get(), matching)
    div(children: [
        input(id: "search", kind: InputKind.Search, label: "Search fruit", value: query.get(), on_input: v => query.set(v)),
        div(id: "results", children: shown.map(f => p(children: [text(f)]))),
        button(id: "count", on_click: () => clicks.update(n => n + 1), children: [text(`Clicks: {clicks.get()}`)]),
    ])
}

fn main() {
    const app = test_app(title: "Fruit", events: [Do.Type(target: "#search", text: "on"), Do.Click(target: "#count")])
    provide App = app {
        while app.wait() {
            app.show(fruit_search(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
filtering for ""
filtering for "on"
window "Fruit"
  searchbox "Search fruit" value="on"
  paragraph
    text "Lemon"
  paragraph
    text "Melon"
  button "Clicks: 1" focused
```

## Capital letters in the search box still find the fruit, as both sides are made lower case before comparing.

```kavach
use roop
use roop.{InputKind, div, p, input, text, use_state, test_app, Do, App}

const fruits = ["Apple", "Banana", "Cherry", "Lemon", "Mango", "Melon"]

fn fruit_search() -> roop.Node {
    const query = use_state("")
    const needle = query.get().lower()
    const shown = fruits.filter(f => f.lower().contains(needle))
    div(children: [
        input(id: "search", kind: InputKind.Search, label: "Search fruit", value: query.get(), on_input: v => query.set(v)),
        div(id: "results", children: shown.map(f => p(children: [text(f)]))),
    ])
}

fn main() {
    const app = test_app(title: "Fruit", events: [Do.Type(target: "#search", text: "AP")])
    provide App = app {
        while app.wait() {
            app.show(fruit_search(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Fruit"
  searchbox "Search fruit" focused value="AP"
  paragraph
    text "Apple"
```

## When nothing matches, the list is replaced with a No matches line, built before the list is given to the element.

```kavach
use roop
use roop.{InputKind, div, p, input, text, use_state, test_app, Do, App}

const fruits = ["Apple", "Banana", "Cherry", "Lemon", "Mango", "Melon"]

fn fruit_search() -> roop.Node {
    const query = use_state("")
    const needle = query.get().lower()
    const shown = fruits.filter(f => f.lower().contains(needle))
    let results = shown.map(f => p(children: [text(f)]))
    if shown.is_empty() {
        results = [p(id: "none", children: [text("No matches")])]
    }
    div(children: [
        input(id: "search", kind: InputKind.Search, label: "Search fruit", value: query.get(), on_input: v => query.set(v)),
        div(id: "results", children: results),
    ])
}

fn main() {
    const app = test_app(title: "Fruit", events: [Do.Type(target: "#search", text: "kiwi")])
    provide App = app {
        while app.wait() {
            app.show(fruit_search(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Fruit"
  searchbox "Search fruit" focused value="kiwi"
  paragraph
    text "No matches"
```
