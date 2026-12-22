---
nav_order: 3
---

# 3. Styles

Styles are CSS, with CSS's names and meanings. Roop checks them while compiling: a misspelt property or a wrong value is an error, not a silent no-op.

<!-- program: styles.kav -->
```kavach
use roop.{button, css, css_var, div, hex, sheet, test_app, text, tw}

// A style sheet, written as CSS. `var(--accent)` is filled in by the page.
const look = sheet".buy { background-color: var(--accent); color: white; padding: 8px 16px }"

fn main() {
    const picked = "#16a34a"
    const app = test_app(styles: [look])
    while app.wait() {
        app.show(div(style: css_var("--accent", hex(picked)), children: [
            button(id: "buy", class: "buy", children: [text("Buy")]),
            button(id: "later", style: tw"rounded-md px-4 py-2", children: [text("Later")]),
            div(id: "note", style: css"margin-top: 12px; font-size: 14px", children: [text("Free delivery in Berlin")]),
        ]))
    }
    print(app.style("#buy", "background-color"))
    print(app.style("#buy", "padding-left"))
    print(app.style("#later", "border-top-left-radius"))
    print(app.style("#note", "font-size"))
}
```

It prints:

```text
rgb(22, 163, 74)
16px
6px
14px
```
<!-- end program -->

- **`sheet"…"`** is a style sheet. Give it to the app, and use its classes with `class:`.
- **`var(--accent)`** reads a variable. `css_var("--accent", hex(picked))` sets it on an element from a value known only while the program runs, and the element's children see it.
- **`tw"…"`** takes Tailwind's utility names: `rounded-md` is a radius of `0.375rem`, 6px.
- **`css"…"`** styles one element, as the HTML `style` attribute does.
- **`app.style(target, property)`** reads the computed value, as a browser's `getComputedStyle` does.

Half-transparent colours are drawn as real light, so they are lighter than in a browser ([2.7 How colours are drawn](../api/02-styles.md#27-how-colours-are-drawn)).

Next: [4. Events and tests](events-and-tests.md). The API: [2. Styles](../api/02-styles.md).
