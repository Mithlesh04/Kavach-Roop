# Data table

A sortable table. Roop has no `table` element and refuses `display: table`, so the table is a CSS grid of two columns: header buttons, then one span per cell. Each grid item is its own box, so the text dump has one line per cell, in tree order. Sorting is `sort_by` on the data, and a slice `[::-1]` turns the order round. API [2.3](../api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), [3.2](../api/03-layout-and-text.md#32-what-is-supported), [9.3](../api/09-testing.md#93-dumps).

## A table laid out with CSS grid; the Price header button sorts the rows from cheapest to dearest.

```kavach
use roop
use roop.{div, p, span, button, text, sheet, use_state, test_app, Do, App}

type Dish {
    name: String
    price: Int
}

type SortKey = Unsorted | ByName | ByPrice

const menu = [Dish(name: "Tea", price: 40), Dish(name: "Dal", price: 120), Dish(name: "Rice", price: 65)]

const table_styles = sheet"#table { display: grid; grid-template-columns: 1fr 1fr }"

fn menu_table() -> roop.Node {
    const sort_key = use_state(SortKey.Unsorted)
    const ascending = use_state(true)
    const pick = (key: SortKey) => {
        if sort_key.get() == key {
            ascending.update(a => not a)
        } else {
            sort_key.set(key)
            ascending.set(true)
        }
    }
    let rows = match sort_key.get() {
        SortKey.Unsorted => menu,
        SortKey.ByName => menu.sort_by(d => d.name),
        SortKey.ByPrice => menu.sort_by(d => d.price),
    }
    if not ascending.get() {
        rows = rows[::-1]
    }
    const caption = match sort_key.get() {
        SortKey.Unsorted => "Sort: none",
        SortKey.ByName => if ascending.get() { "Sort: name up" } else { "Sort: name down" },
        SortKey.ByPrice => if ascending.get() { "Sort: price up" } else { "Sort: price down" },
    }
    let cells = [
        button(id: "sort-name", on_click: () => pick(SortKey.ByName), children: [text("Dish")]),
        button(id: "sort-price", on_click: () => pick(SortKey.ByPrice), children: [text("Price")]),
    ]
    for d in rows {
        cells.push(span(children: [text(d.name)]))
        cells.push(span(children: [text(`{d.price}`)]))
    }
    div(children: [p(id: "caption", children: [text(caption)]), div(id: "table", children: cells)])
}

fn main() {
    const app = test_app(title: "Menu", styles: [table_styles], events: [Do.Click(target: "#sort-price")])
    provide App = app {
        while app.wait() {
            app.show(menu_table(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Sort: price up

Dish
Price
Tea
40
Rice
65
Dal
120
```
