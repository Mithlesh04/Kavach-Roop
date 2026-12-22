# Master detail

A list on one side and the picked item's details on the other. The selection is one `use_state` holding an id (`Int?`, `none` before a pick) or an index, and the detail is worked out from it on every render. API [4.3](../api/04-state-and-hooks.md#43-use_state), [5.4](../api/05-events-and-input.md#54-focus-and-the-keyboard), [9.3](../api/09-testing.md#93-dumps).

## Tab twice reaches the second contact and Enter picks it, with no mouse.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

type Contact {
    id: Int
    name: String
    city: String
}

const contacts = [Contact(id: 1, name: "Anna", city: "Rome"), Contact(id: 2, name: "Liam", city: "Paris")]

fn details(contact: Contact?) -> roop.Node {
    if let c = contact {
        p(id: "detail", children: [text(`{c.name}, {c.city}`)])
    } else {
        p(id: "detail", children: [text("Pick a contact")])
    }
}

fn address_book() -> roop.Node {
    const selected = use_state<Int?>(none)
    div(children: [
        div(id: "list", children: contacts.map(c => button(id: `contact-{c.id}`, on_click: () => selected.set(c.id), children: [text(c.name)]))),
        details(if let id = selected.get() { contacts.find(c => c.id == id) } else { none }),
    ])
}

fn main() {
    const app = test_app(title: "Contacts", events: [Do.Tab, Do.Tab, Do.Key(key: "Enter")])
    provide App = app {
        while app.wait() {
            app.show(address_book(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Contacts"
  button "Anna"
  button "Liam" focused
  paragraph
    text "Liam, Paris"
```

## A Next button in the detail moves to the following contact and wraps from the last one to the first.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

type Contact {
    name: String
    city: String
}

const contacts = [Contact(name: "Anna", city: "Rome"), Contact(name: "Liam", city: "Paris")]

fn address_book() -> roop.Node {
    const index = use_state(0)
    const shown = contacts[index.get()]
    let names: [roop.Node] = []
    for (i, c) in contacts.enumerate() {
        names.push(button(id: `contact-{i}`, on_click: () => index.set(i), children: [text(c.name)]))
    }
    div(children: [
        div(id: "list", children: names),
        p(id: "detail", children: [text(`{shown.name}, {shown.city}`)]),
        button(id: "next", on_click: () => index.update(i => (i + 1) % contacts.len()), children: [text("Next")]),
    ])
}

fn main() {
    const app = test_app(title: "Contacts", events: [Do.Click(target: "#contact-1"), Do.Click(target: "#next")])
    provide App = app {
        while app.wait() {
            app.show(address_book(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Contacts"
  button "Anna"
  button "Liam"
  paragraph
    text "Anna, Rome"
  button "Next" focused
```

## Before any contact is picked, the detail side asks for one, as the selection starts as none.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, App}

type Contact {
    id: Int
    name: String
    city: String
}

const contacts = [Contact(id: 1, name: "Anna", city: "Rome"), Contact(id: 2, name: "Liam", city: "Paris")]

fn details(contact: Contact?) -> roop.Node {
    if let c = contact {
        p(id: "detail", children: [text(`{c.name}, {c.city}`)])
    } else {
        p(id: "detail", children: [text("Pick a contact")])
    }
}

fn address_book() -> roop.Node {
    const selected = use_state<Int?>(none)
    div(children: [
        div(id: "list", children: contacts.map(c => button(id: `contact-{c.id}`, on_click: () => selected.set(c.id), children: [text(c.name)]))),
        details(if let id = selected.get() { contacts.find(c => c.id == id) } else { none }),
    ])
}

fn main() {
    const app = test_app(title: "Contacts")
    provide App = app {
        while app.wait() {
            app.show(address_book(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Contacts"
  button "Anna"
  button "Liam"
  paragraph
    text "Pick a contact"
```

## A list of contacts as buttons; clicking one shows its details after the list.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

type Contact {
    id: Int
    name: String
    phone: String
    city: String
}

const contacts = [
    Contact(id: 1, name: "Anna", phone: "555-0101", city: "Rome"),
    Contact(id: 2, name: "Liam", phone: "555-0102", city: "Paris"),
    Contact(id: 3, name: "Maria", phone: "555-0103", city: "Rio"),
]

fn details(contact: Contact?) -> roop.Node {
    if let c = contact {
        div(id: "detail", children: [
            p(children: [text(c.name)]),
            p(children: [text(`Phone: {c.phone}`)]),
            p(children: [text(`City: {c.city}`)]),
        ])
    } else {
        p(id: "detail", children: [text("Pick a contact")])
    }
}

fn address_book() -> roop.Node {
    const selected = use_state<Int?>(none)
    div(children: [
        div(id: "list", children: contacts.map(c => button(id: `contact-{c.id}`, on_click: () => selected.set(c.id), children: [text(c.name)]))),
        details(if let id = selected.get() { contacts.find(c => c.id == id) } else { none }),
    ])
}

fn main() {
    const app = test_app(title: "Contacts", events: [Do.Click(target: "#contact-2")])
    provide App = app {
        while app.wait() {
            app.show(address_book(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Contacts"
  button "Anna"
  button "Liam" focused
  button "Maria"
  paragraph
    text "Liam"
  paragraph
    text "Phone: 555-0102"
  paragraph
    text "City: Paris"
```

## Removing the contact being shown leaves the selection pointing at nothing, so the detail asks for a contact again.

```kavach
use roop
use roop.{div, p, button, text, use_state, test_app, Do, App}

type Contact {
    id: Int
    name: String
    city: String
}

fn details(contact: Contact?, people: roop.State<[Contact]>) -> roop.Node {
    if let c = contact {
        div(id: "detail", children: [
            p(children: [text(`{c.name}, {c.city}`)]),
            button(id: "remove", on_click: () => people.update(all => all.filter(x => x.id != c.id)), children: [text("Remove")]),
        ])
    } else {
        p(id: "detail", children: [text("Pick a contact")])
    }
}

fn address_book() -> roop.Node {
    const people = use_state([Contact(id: 1, name: "Anna", city: "Rome"), Contact(id: 2, name: "Liam", city: "Paris")])
    const selected = use_state<Int?>(none)
    div(children: [
        div(id: "list", children: people.get().map(c => button(id: `contact-{c.id}`, on_click: () => selected.set(c.id), children: [text(c.name)]))),
        details(if let id = selected.get() { people.get().find(c => c.id == id) } else { none }, people),
    ])
}

fn main() {
    const app = test_app(title: "Contacts", events: [Do.Click(target: "#contact-2"), Do.Click(target: "#remove")])
    provide App = app {
        while app.wait() {
            app.show(address_book(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Contacts"
  button "Anna"
  paragraph
    text "Pick a contact"
```
