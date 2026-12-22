# Shopping cart

A shop and its cart: products with `Decimal` prices, Add buttons that make a line or raise its quantity (`with`), Remove buttons, and an exact total. Money is a `Decimal`, which prints with its places (Kavach spec 1.11), so `2.50` stays `2.50`. API [1.5](../api/01-elements.md#15-components), [4.3](../api/04-state-and-hooks.md#43-use_state), [9.3](../api/09-testing.md#93-dumps).

## A shop with Decimal prices: adding Tea and Cake makes two cart lines and an exact total of 6.75.

```kavach
use roop
use roop.{div, p, span, button, text, sheet, use_state, test_app, Do, App}

type Product {
    id: Int
    name: String
    price: Decimal
}

type Line {
    product: Product
    qty: Int
}

const products = [Product(id: 1, name: "Tea", price: 2.50), Product(id: 2, name: "Cake", price: 4.25)]

const shop_styles = sheet".row { display: flex; gap: 8px }"

fn add_line(lines: [Line], product: Product) -> [Line] {
    if lines.any(l => l.product.id == product.id) {
        lines.map(l => if l.product.id == product.id { l with { qty: l.qty + 1 } } else { l })
    } else {
        lines + [Line(product: product, qty: 1)]
    }
}

fn cart_total(lines: [Line]) -> Decimal {
    let total: Decimal = 0.00
    for line in lines {
        total += line.product.price * Decimal(line.qty)
    }
    total
}

fn shop() -> roop.Node {
    const lines = use_state<[Line]>([])
    let parts = products.map(item => div(class: "row", children: [
        span(children: [text(`{item.name} {item.price}`)]),
        button(id: `add-{item.id}`, label: `Add {item.name}`, on_click: () => lines.update(ls => add_line(ls, item)), children: [text("Add")]),
    ]))
    if lines.get().is_empty() {
        parts.push(p(id: "total", children: [text("Your cart is empty")]))
    } else {
        for line in lines.get() {
            const id = line.product.id
            parts.push(div(class: "row", children: [
                span(children: [text(`{line.product.name} x{line.qty}`)]),
                button(id: `remove-{id}`, label: `Remove {line.product.name}`, on_click: () => lines.update(ls => ls.filter(l => l.product.id != id)), children: [text("Remove")]),
            ]))
        }
        parts.push(p(id: "total", children: [text(`Total: {cart_total(lines.get())}`)]))
    }
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Shop", styles: [shop_styles], events: [Do.Click(target: "#add-1"), Do.Click(target: "#add-2")])
    provide App = app {
        while app.wait() {
            app.show(shop(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Tea 2.50
Add
Cake 4.25
Add
Tea x1
Remove
Cake x1
Remove

Total: 6.75
```

## The offer code is copied from a readonly field with the system's shortcuts and pasted into the coupon field; a test app has its own clipboard, empty at start.

```kavach
use roop
use roop.{div, p, input, text, use_state, test_app, Do, App}

fn checkout() -> roop.Node {
    const coupon = use_state("")
    div(children: [
        input(id: "offer", label: "Offer code", value: "TEA10", readonly: true),
        input(id: "coupon", label: "Coupon", value: coupon.get(), on_input: typed => coupon.set(typed)),
        p(id: "applied", children: [text(`Coupon: {coupon.get()}`)]),
    ])
}

fn main() {
    const app = test_app(title: "Checkout", events: [
        Do.Focus(target: "#offer"),
        Do.Shortcut(keys: "Ctrl+A"),
        Do.Shortcut(keys: "Ctrl+C"),
        Do.Focus(target: "#coupon"),
        Do.Shortcut(keys: "Ctrl+V"),
    ])
    provide App = app {
        while app.wait() {
            app.show(checkout(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Coupon: TEA10
```
