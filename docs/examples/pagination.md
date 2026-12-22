# Pagination

A long list shown a page at a time: the page number in `use_state`, a slice of the list (`orders[start:start + page_size]`, cut to the list's end, Kavach spec 2.19), and Previous and Next buttons disabled at the ends. API [4.3](../api/04-state-and-hooks.md#43-use_state), [8.4](../api/08-accessibility.md#84-states-and-actions), [9.3](../api/09-testing.md#93-dumps).

## Seven orders, three a page: the first page shows orders 1 to 3, and Previous is disabled.

```kavach
use roop
use roop.{div, p, button, text, sheet, use_state, test_app, App}

const orders = ["Order 1", "Order 2", "Order 3", "Order 4", "Order 5", "Order 6", "Order 7"]
const page_size = 3

const pager_styles = sheet".pager { display: flex; gap: 8px } button:disabled { opacity: 0.5 }"

fn order_pages() -> roop.Node {
    const page = use_state(1)
    const pages = (orders.len() + page_size - 1) / page_size
    const start = (page.get() - 1) * page_size
    let parts = orders[start:start + page_size].map(o => p(children: [text(o)]))
    parts.push(p(id: "where", children: [text(`Page {page.get()} of {pages}`)]))
    parts.push(div(class: "pager", children: [
        button(id: "prev", disabled: page.get() == 1, on_click: () => page.update(n => n - 1), children: [text("Previous")]),
        button(id: "next", disabled: page.get() == pages, on_click: () => page.update(n => n + 1), children: [text("Next")]),
    ]))
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Orders", styles: [pager_styles])
    provide App = app {
        while app.wait() {
            app.show(order_pages(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Orders"
  paragraph
    text "Order 1"
  paragraph
    text "Order 2"
  paragraph
    text "Order 3"
  paragraph
    text "Page 1 of 3"
  button "Previous" disabled
  button "Next"
```

## The last page holds the one order left, as a slice past the end is cut to the list; its Next button is disabled and drawn faded.

```kavach
use roop
use roop.{div, p, button, text, sheet, use_state, test_app, Do, App}

const orders = ["Order 1", "Order 2", "Order 3", "Order 4", "Order 5", "Order 6", "Order 7"]
const page_size = 3

const pager_styles = sheet".pager { display: flex; gap: 8px } button:disabled { opacity: 0.5 }"

fn order_pages() -> roop.Node {
    const page = use_state(1)
    const pages = (orders.len() + page_size - 1) / page_size
    const start = (page.get() - 1) * page_size
    let parts = orders[start:start + page_size].map(o => p(children: [text(o)]))
    parts.push(p(id: "where", children: [text(`Page {page.get()} of {pages}`)]))
    parts.push(div(class: "pager", children: [
        button(id: "prev", disabled: page.get() == 1, on_click: () => page.update(n => n - 1), children: [text("Previous")]),
        button(id: "next", disabled: page.get() == pages, on_click: () => page.update(n => n + 1), children: [text("Next")]),
    ]))
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Orders", styles: [pager_styles], events: [Do.Click(target: "#next"), Do.Click(target: "#next")])
    provide App = app {
        while app.wait() {
            app.show(order_pages(key: "root"))
        }
    }
    print(app.text())
    print(app.style("#next", "opacity"))
}
```

It prints:

```text
Order 7

Page 3 of 3

Previous
Next
0.5
```

## Next moves to page 2: orders 4 to 6, both buttons enabled, and Next keeps focus.

```kavach
use roop
use roop.{div, p, button, text, sheet, use_state, test_app, Do, App}

const orders = ["Order 1", "Order 2", "Order 3", "Order 4", "Order 5", "Order 6", "Order 7"]
const page_size = 3

const pager_styles = sheet".pager { display: flex; gap: 8px } button:disabled { opacity: 0.5 }"

fn order_pages() -> roop.Node {
    const page = use_state(1)
    const pages = (orders.len() + page_size - 1) / page_size
    const start = (page.get() - 1) * page_size
    let parts = orders[start:start + page_size].map(o => p(children: [text(o)]))
    parts.push(p(id: "where", children: [text(`Page {page.get()} of {pages}`)]))
    parts.push(div(class: "pager", children: [
        button(id: "prev", disabled: page.get() == 1, on_click: () => page.update(n => n - 1), children: [text("Previous")]),
        button(id: "next", disabled: page.get() == pages, on_click: () => page.update(n => n + 1), children: [text("Next")]),
    ]))
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Orders", styles: [pager_styles], events: [Do.Click(target: "#next")])
    provide App = app {
        while app.wait() {
            app.show(order_pages(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Orders"
  paragraph
    text "Order 4"
  paragraph
    text "Order 5"
  paragraph
    text "Order 6"
  paragraph
    text "Page 2 of 3"
  button "Previous"
  button "Next" focused
```

## One button per page number, made with a for loop over the pages; clicking 3 jumps to the last page.

```kavach
use roop
use roop.{div, p, button, text, sheet, use_state, test_app, Do, App}

const orders = ["Order 1", "Order 2", "Order 3", "Order 4", "Order 5", "Order 6", "Order 7"]
const page_size = 3

const pager_styles = sheet".pager { display: flex; gap: 8px } .current { font-weight: bold }"

fn order_pages() -> roop.Node {
    const page = use_state(1)
    const pages = (orders.len() + page_size - 1) / page_size
    const start = (page.get() - 1) * page_size
    let numbers: [roop.Node] = []
    for n in 1..=pages {
        numbers.push(button(id: `page-{n}`, class: if n == page.get() { "current" } else { "" }, on_click: () => page.set(n), children: [text(`{n}`)]))
    }
    let parts = orders[start:start + page_size].map(o => p(children: [text(o)]))
    parts.push(div(class: "pager", children: numbers))
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Orders", styles: [pager_styles], events: [Do.Click(target: "#page-3")])
    provide App = app {
        while app.wait() {
            app.show(order_pages(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Order 7

1
2
3
```
