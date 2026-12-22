# Responsive layout

A layout that changes with the window's width through `@media (max-width: …)` in a sheet. `Do.Resize` changes the window's size, which needs a render (API 4.1), and the sheet's rules follow. The `main` element is written `roop.main(...)`, never imported, as `main` is the program's entry. API [2.3](../api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), [3.1](../api/03-layout-and-text.md#31-the-rule), [9.2](../api/09-testing.md#92-scripted-events-do), [9.3](../api/09-testing.md#93-dumps).

## Under 300 px the layout's flex-direction turns to column, and back to row when the window is wide again.

```kavach
use roop
use roop.{div, nav, text, sheet, test_app, Do}

const layout_styles = sheet"#layout { display: flex } @media (max-width: 300px) { #layout { flex-direction: column } }"

fn page() -> roop.Node {
    div(id: "layout", children: [
        nav(id: "sidebar", children: [text("Menu")]),
        roop.main(id: "content", children: [text("Inbox")]),
    ])
}

fn main() {
    const app = test_app(title: "Mail", styles: [layout_styles], events: [Do.Resize(width: 280, height: 300), Do.Resize(width: 400, height: 300)])
    while app.wait() {
        app.show(page())
        print(app.style("#layout", "flex-direction"))
    }
}
```

It prints:

```text
row
column
row
```

## A @media (max-width: 300px) rule hides the sidebar; resizing the window to 280 px renders again without it.

```kavach
use roop
use roop.{div, nav, text, sheet, test_app, Do}

const layout_styles = sheet"#layout { display: flex } #sidebar { width: 100px } #content { flex: 1 } @media (max-width: 300px) { #sidebar { display: none } }"

fn page() -> roop.Node {
    div(id: "layout", children: [
        nav(id: "sidebar", children: [text("Menu")]),
        roop.main(id: "content", children: [text("Inbox")]),
    ])
}

fn main() {
    const app = test_app(title: "Mail", styles: [layout_styles], events: [Do.Resize(width: 280, height: 300)])
    while app.wait() {
        app.show(page())
        print(app.text())
    }
}
```

It prints:

```text
Menu
Inbox
Inbox
```

## A flex layout with a 100 px sidebar and a main area that takes the rest; with a reset sheet each box can be worked out by hand.

```kavach
use roop
use roop.{div, nav, text, sheet, test_app}

const layout_styles = sheet"* { margin: 0; padding: 0 } #layout { display: flex } #sidebar { width: 100px } #content { flex: 1 }"

fn page() -> roop.Node {
    div(id: "layout", children: [
        nav(id: "sidebar", children: [text("Menu")]),
        roop.main(id: "content", children: [text("Inbox")]),
    ])
}

fn main() {
    const app = test_app(title: "Mail", styles: [layout_styles])
    while app.wait() {
        app.show(page())
    }
    print(app.layout())
}
```

It prints:

```text
body 0,0 400x300
  div#layout 0,0 400x16
    nav#sidebar 0,0 100x16
      "Menu" 0,0 64x16
    main#content 100,0 300x16
      "Inbox" 100,0 80x16
```

## Narrow, then wide again: the sidebar hidden by @media comes back, with no state in the program.

```kavach
use roop
use roop.{div, nav, text, sheet, test_app, Do}

const layout_styles = sheet"#layout { display: flex } #sidebar { width: 100px } #content { flex: 1 } @media (max-width: 300px) { #sidebar { display: none } }"

fn page() -> roop.Node {
    div(id: "layout", children: [
        nav(id: "sidebar", children: [text("Menu")]),
        roop.main(id: "content", children: [text("Inbox")]),
    ])
}

fn main() {
    const app = test_app(title: "Mail", styles: [layout_styles], events: [Do.Resize(width: 280, height: 300), Do.Resize(width: 400, height: 300)])
    while app.wait() {
        app.show(page())
    }
    print(app.text())
}
```

It prints:

```text
Menu
Inbox
```
