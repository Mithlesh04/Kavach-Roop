# 1. Elements

## 1.1 An element is a function call

Each element is a function of package `roop` that gives a `Node`. Its name is the HTML element's name. Its attributes are named arguments, and its content is `children`:

```kavach
use roop.{div, h1, p, text}

fn card(title: String, body: String) -> roop.Node {
    div(class: "card", children: [
        h1(children: [text(title)]),
        p(children: [text(body)]),
    ])
}
```

- `roop.Node` is a value like any other: it can be kept in a `const`, put in a list, compared with `==` and returned. Making one draws nothing; `app.show` (4.1) draws.
- Every argument is passed by name, except `text`'s one value: `text("Hi")`.
- An attribute the element doesn't have is a compile error, `arguments` (Kavach spec 13.6): `img(children: [...])` is refused, as `img` is a void element with no `children` parameter.
- The list of elements, with each one's attributes, default style and role, is the catalog's `elements-*.toml` files, one per kind ([catalog/README.md](https://github.com/Mithlesh04/Kavach-Roop/blob/main/catalog/README.md#the-elements)). It is the only list: the code and the cases are made from it.

## 1.2 Text

`text(value: String) -> Node` is a run of text. It is the only way to put text in a tree: a `String` in `children` is a `type-mismatch` compile error, whose fix wraps it in `text(...)`.

- Text is shown exactly as given. It is never read as markup: `text("<b>hi</b>")` shows the seven characters `<b>hi</b>`. There is no way to put markup in from a string.
- White space collapses as CSS's `white-space: normal` says, unless a style sets `white-space` (3.4).
- `br()` is a line break, as HTML's `<br>`.

## 1.3 Attributes every element takes

| Attribute | Type | Default | Meaning |
|---|---|---|---|
| `id` | `String` | `""` | As HTML's `id`. It also tells siblings apart across renders (4.6). Two siblings with the same non-empty `id` are a panic that names it. |
| `class` | `String` | `""` | Class names separated by spaces, matched by style sheets (2.3) |
| `style` | `roop.Style` | no style | Declarations for this element alone (2.1), stronger than any class |
| `title` | `String` | `""` | A tooltip, shown after the pointer rests on the element for 500 ms |
| `hidden` | `Bool` | `false` | As HTML's `hidden`: the element isn't shown and takes no space (`display: none`) |
| `tab_index` | `Int?` | `none` | As HTML's `tabindex`: `0` puts the element in the Tab order; `-1` keeps it out of the Tab order, but a click or `roop.focus` still focuses it (5.4) |
| `label` | `String` | `""` | The name a screen reader says, as `aria-label` (8.2) |
| `role` | `roop.Role?` | the element's | As `role`: changes what a screen reader calls it (8.1) |
| `expanded` | `Bool?` | `none` | As `aria-expanded`: the state `expanded` (8.4) |
| `selected` | `Bool?` | `none` | As `aria-selected`: the state `selected` (8.4). `option` has its own `selected: Bool = false` (5.3) |
| `dir` | `roop.Dir?` | `none` | As HTML's `dir`: `Dir.Ltr`, `Dir.Rtl` or `Dir.Auto` (3.3) |

```kavach
button(id: "menu", expanded: open.get(), on_click: () => open.update(o => !o), children: [text("Menu")])
p(dir: Dir.Rtl, children: [text("שלום")])
```

The handlers every element takes are in [05-events-and-input.md](05-events-and-input.md#51-handlers). Each element's own attributes (`href`, `src`, `value`, `checked`, `disabled`, …) are in the catalog.

- These attributes don't apply to desktop elements (`window`, `menu_bar`, `menu`, `menu_item`, `menu_separator`, `context_menu`, `tray`, `drag_source`, 6.2 to 6.5): those take only their own.
- `fragment` takes only `children`, and `nothing` takes no attribute (1.4).

## 1.4 Children

`children: [roop.Node]` holds an element's content, in order. Its default is `[]`.

- **Children that show only sometimes, or one per item of data,** are written in the list itself. An item of a list literal may be an `if` or a `for` (Kavach spec 2.2, decision 0201). An `if` gives its branch's item, or no item when its condition is false and it has no `else`. A `for` gives one item per round: the last line of its body.

```kavach
fn page(signed_in: Bool, names: [String]) -> roop.Node {
    div(children: [
        header(),
        if signed_in { account_link() },
        for n in names { li(children: [text(n)]) },
    ])
}
```

- **A list built first** works too, and suits a list made in several steps: `let items = [header()]`, then `items.push(...)` inside an `if` or a `for`, then `div(children: items)`. `map` gives a list from data when each item is a plain element: `ul(children: names.map(n => li(children: [text(n)])))`.
- **A component that keeps state** (a hook, 4.2) can't be called inside a lambda, so not in `map`. In a list literal's `for` it needs a key, as in any loop (Kavach spec 3.11): `for t in todos { todo_row(t, key: t.id) }` (4.6).
- `fragment(children: [...])` groups nodes with no element of its own, as React's `<>…</>`. Its children take its place in the parent. It takes no other attribute.
- `nothing()` is a node that shows nothing. It is `fragment(children: [])`, and takes no attribute.

## 1.5 Components

A component is a function that gives a `roop.Node`. Its parameters are its props:

```kavach
fn price_tag(amount: Decimal, currency: String = "EUR") -> roop.Node {
    span(class: "price", children: [text(`{amount} {currency}`)])
}
```

- A component with many props may take one record, and a caller changes a few with `with` (Kavach spec 2.4). There is no spread syntax (a maintainer's choice, 2026-12-06):

```kavach
type ButtonProps {
    label: String
    kind: String = "primary"
    disabled: Bool = false
}

fn fancy_button(props: ButtonProps, on_click: fn()) -> roop.Node {
    button(class: `btn btn-{props.kind}`, disabled: props.disabled, on_click: on_click, children: [text(props.label)])
}

const base = ButtonProps(label: "Save")
const danger = base with { kind: "danger" }
```

- A component that calls a hook is a hook (Kavach spec 3.11), with the rules of 4.2.
- A component may take children: a parameter `children: [roop.Node] = []` is an ordinary parameter. Slots are more named parameters (`header: roop.Node`, `footer: roop.Node`), not one special list.

## 1.6 The HTML-shaped form

Kavach 1.1.0 has tags (its spec 1.16, still experimental there): a tag is a function call. `<div class="card"><p>{name}</p></div>` is the same call as `div(class: "card", children: [p(children: [text(name)])])`, and the two forms mix.

```kavach
fn card(title: String, children: [Node] = []) -> Node {
    <div class="card">
        <h2>{title}</h2>
        {children}
    </div>
}

fn cart() -> Node {
    const count = use_state(0)
    <card title="Cart">
        <p>Items: {count.get()}</p>
        <button on_click={() => count.update(n => n + 1)}>Add</button>
    </card>
}
```

- Elements and components are written alike, by their function's name in `snake_case`: `<card>`, `<cart_row>`, `<roop.main>`. `<Card>` is a compile error that offers `card`. A tag's function must be in scope, as for a call (`use roop.{div, h2}`).
- Content goes to the `children` parameter. Text in it is a text node (`roop.Node` implements Kavach's `std.markup.FromText`), with each hole's value written in; a hole holding a `Node` or a list of them is put in as it is.
- The rest (attributes with `{…}`, `disabled` for `true`, `key`, `if` and `for` in a hole, `<br />`) is as Kavach spec 1.16 and [docs/design/tags.md](../design/tags.md) say.
- The corpus writes the call form, and makes the tag form of each case mechanically ([tests/format.md](https://github.com/Mithlesh04/Kavach-Roop/blob/main/tests/format.md#forms-of-the-same-case)); that isn't done yet. Cases of tags themselves: [tests/components/tags](../../tests/components/tags/README.md).
