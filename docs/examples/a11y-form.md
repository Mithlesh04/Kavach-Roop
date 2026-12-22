# A11y form

A form built for screen readers first: every field named by `label(for_id:)` (or `label:` where there is no visible caption), a message with the `Alert` role, focus moved to the field that needs fixing, and decorative images left out with `alt: ""`. The framework warns about a control with no name, once per path. API [8](../api/08-accessibility.md), [5.4](../api/05-events-and-input.md#54-focus-and-the-keyboard).

## A sign-up that needs the terms ticked: the message is a paragraph with role Alert, so a screen reader finds it as an alert.

```kavach
use roop
use roop.{InputKind, div, p, span, input, button, text, use_state, test_app, Do, App}

fn signup() -> roop.Node {
    const accepted = use_state(false)
    const error = use_state("")
    const create = () => {
        if not accepted.get() {
            error.set("Accept the terms first")
        }
    }
    let parts = [
        div(children: [
            input(id: "terms", kind: InputKind.Checkbox, label: "I accept the terms", checked: accepted.get(), on_change: change => accepted.set(change.checked)),
            span(children: [text("I accept the terms")]),
        ]),
    ]
    if not error.get().is_empty() {
        parts.push(p(id: "terms-error", role: roop.Role.Alert, children: [text(error.get())]))
    }
    parts.push(button(id: "create", on_click: create, children: [text("Create account")]))
    div(children: parts)
}

fn main() {
    const app = test_app(title: "Sign up", events: [Do.Click(target: "#create")])
    provide App = app {
        while app.wait() {
            app.show(signup(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Sign up"
  checkbox "I accept the terms"
  text "I accept the terms"
  alert
    text "Accept the terms first"
  button "Create account" focused
```

## An image that only decorates takes alt "", which leaves it out of the a11y tree, so a screen reader reads only the greeting.

```kavach
use roop
use roop.{div, p, img, text, test_app}
use std.image

fn welcome() -> roop.Node {
    const stripe = roop.Image.pixels(image.new(1, 1, [37, 99, 235, 255]))
    div(children: [
        img(src: stripe, alt: "", width: 400, height: 4),
        p(children: [text("Hello, Anna")]),
    ])
}

fn main() {
    const app = test_app(title: "Welcome")
    while app.wait() {
        app.show(welcome())
    }
    print(app.a11y())
}
```

It prints:

```text
window "Welcome"
  paragraph
    text "Hello, Anna"
```

## Sending with an empty email shows the message after the field and moves focus to the field with roop.focus, so a keyboard user lands where the fix goes.

```kavach
use roop
use roop.{InputKind, form, div, p, label, input, button, text, sheet, use_state, test_app, Do, App}

const form_styles = sheet".field { display: flex; flex-direction: column }"

fn contact_form() -> roop.Node {
    const email = use_state("")
    const error = use_state("")
    const send = () => {
        if not email.get().contains("@") {
            error.set("Enter your email")
            const _ = roop.focus("email")
        } else {
            error.set("")
        }
    }
    let parts = [
        div(class: "field", children: [
            label(for_id: "email", children: [text("Email")]),
            input(id: "email", kind: InputKind.Email, value: email.get(), on_input: v => email.set(v)),
        ]),
    ]
    if not error.get().is_empty() {
        parts.push(p(id: "email-error", role: roop.Role.Alert, children: [text(error.get())]))
    }
    parts.push(button(id: "send", on_click: send, children: [text("Send")]))
    form(id: "contact", children: parts)
}

fn main() {
    const app = test_app(title: "Contact", styles: [form_styles], events: [Do.Click(target: "#send")])
    provide App = app {
        while app.wait() {
            app.show(contact_form(key: "root"))
        }
    }
    print(app.text())
    print(app.focused())
}
```

It prints:

```text
Email

Enter your email

Send
body > form#contact > div > input#email
```

## Every field is named by a label element pointing at its id, so a render gives no warning about a control with no name.

```kavach
use roop
use roop.{InputKind, form, div, label, input, button, text, sheet, use_state, test_app, App}

const form_styles = sheet".field { display: flex; flex-direction: column }"

fn field(id: String, caption: String, kind: InputKind, value: roop.State<String>) -> roop.Node {
    div(class: "field", children: [
        label(for_id: id, children: [text(caption)]),
        input(id: id, kind: kind, value: value.get(), on_input: v => value.set(v)),
    ])
}

fn contact_form() -> roop.Node {
    const email = use_state("")
    const phone = use_state("")
    form(id: "contact", children: [
        field("email", "Email", InputKind.Email, email),
        field("phone", "Phone", InputKind.Tel, phone),
        button(id: "send", children: [text("Send")]),
    ])
}

fn main() {
    const app = test_app(title: "Contact", styles: [form_styles])
    provide App = app {
        while app.wait() {
            app.show(contact_form(key: "root"))
        }
    }
    print(app.text())
    print(app.warnings().len())
}
```

It prints:

```text
Email
Phone
Send
0
```

## A phone field with no label, title or label(for_id:) has no name; the framework warns once, naming the field's path.

```kavach
use roop
use roop.{InputKind, form, div, label, input, button, text, use_state, test_app, App}

fn contact_form() -> roop.Node {
    const email = use_state("")
    const phone = use_state("")
    form(id: "contact", children: [
        div(children: [
            label(for_id: "email", children: [text("Email")]),
            input(id: "email", kind: InputKind.Email, value: email.get(), on_input: v => email.set(v)),
        ]),
        div(children: [
            input(id: "phone", kind: InputKind.Tel, value: phone.get(), on_input: v => phone.set(v)),
        ]),
        button(id: "send", children: [text("Send")]),
    ])
}

fn main() {
    const app = test_app(title: "Contact")
    provide App = app {
        while app.wait() {
            app.show(contact_form(key: "root"))
        }
    }
    for warning in app.warnings() {
        print(warning)
    }
}
```

It prints:

```text
roop: the input at body > form#contact > div > input#phone has no name
```
