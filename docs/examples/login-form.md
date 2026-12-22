# Login form, part 1

A sign-in form and its forgot-password form: fields named by `label(for_id:)`, controlled values (`value` and `on_input`), a check on submit with a message, Enter handled by the form's `on_key` (it bubbles up from the focused field), a disabled button, and a welcome view that replaces the form. API [4.3](../api/04-state-and-hooks.md#43-use_state), [5.2](../api/05-events-and-input.md#52-the-order-events-go-in), [5.3](../api/05-events-and-input.md#53-form-controls), [8.2](../api/08-accessibility.md#82-names).

## Continue is disabled until both fields hold text; clicking it early reaches no handler, so the form stays.

```kavach
use roop
use roop.{InputKind, form, div, h1, label, input, button, text, sheet, use_state, test_app, Do, App}

const login_styles = sheet".field { display: flex; flex-direction: column }"

fn field(id: String, caption: String, kind: InputKind, value: roop.State<String>) -> roop.Node {
    div(class: "field", children: [
        label(for_id: id, children: [text(caption)]),
        input(id: id, kind: kind, value: value.get(), on_input: v => value.set(v)),
    ])
}

fn login() -> roop.Node {
    const email = use_state("")
    const password = use_state("")
    const user = use_state("")
    const ready = not email.get().is_empty() and not password.get().is_empty()
    form(id: "login", children: [
        h1(children: [text("Sign in")]),
        field("email", "Email", InputKind.Email, email),
        field("password", "Password", InputKind.Password, password),
        button(id: "continue", disabled: not ready, on_click: () => user.set(email.get()), children: [text("Continue")]),
    ])
}

fn main() {
    const app = test_app(title: "Sign in", styles: [login_styles], events: [Do.Click(target: "#continue")])
    provide App = app {
        while app.wait() {
            app.show(login(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Sign in
Email
Password
Continue
```

## Enter on the empty form runs the same check as Continue, and the message appears above the button.

```kavach
use roop
use roop.{InputKind, form, div, h1, p, label, input, button, text, sheet, use_state, test_app, Do, App}

const login_styles = sheet".field { display: flex; flex-direction: column }"

fn field(id: String, caption: String, kind: InputKind, value: roop.State<String>) -> roop.Node {
    div(class: "field", children: [
        label(for_id: id, children: [text(caption)]),
        input(id: id, kind: kind, value: value.get(), on_input: v => value.set(v)),
    ])
}

fn login() -> roop.Node {
    const email = use_state("")
    const password = use_state("")
    const error = use_state("")
    const submit = () => {
        if not email.get().contains("@") {
            error.set("Enter your email")
        } else if password.get().len() < 8 {
            error.set("Password too short")
        } else {
            error.set("")
        }
    }
    let parts = [
        h1(children: [text("Sign in")]),
        field("email", "Email", InputKind.Email, email),
        field("password", "Password", InputKind.Password, password),
    ]
    if not error.get().is_empty() {
        parts.push(p(id: "error", children: [text(error.get())]))
    }
    parts.push(button(id: "continue", on_click: submit, children: [text("Continue")]))
    form(id: "login", on_key: press => {
        if press.key == "Enter" {
            submit()
            press.stop()
            press.prevent()
            return
        }
    }, children: parts)
}

fn main() {
    const app = test_app(title: "Sign in", styles: [login_styles], events: [Do.Focus(target: "#email"), Do.Key(key: "Enter")])
    provide App = app {
        while app.wait() {
            app.show(login(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Sign in
Email
Password

Enter your email

Continue
```

## A first Enter on the empty form shows a message; after both fields are filled, Enter signs in and the message is gone.

```kavach
use roop
use roop.{InputKind, form, div, h1, p, label, input, button, text, sheet, use_state, test_app, Do, App}

const login_styles = sheet".field { display: flex; flex-direction: column }"

fn field(id: String, caption: String, kind: InputKind, value: roop.State<String>) -> roop.Node {
    div(class: "field", children: [
        label(for_id: id, children: [text(caption)]),
        input(id: id, kind: kind, value: value.get(), on_input: v => value.set(v)),
    ])
}

fn login() -> roop.Node {
    const email = use_state("")
    const password = use_state("")
    const error = use_state("")
    const user = use_state("")
    if not user.get().is_empty() {
        return div(children: [
            p(children: [text(`Signed in: {user.get()}`)]),
            button(id: "sign-out", on_click: () => user.set(""), children: [text("Sign out")]),
        ])
    }
    const submit = () => {
        if not email.get().contains("@") {
            error.set("Enter your email")
        } else if password.get().len() < 8 {
            error.set("Password too short")
        } else {
            error.set("")
            user.set(email.get())
        }
    }
    let parts = [
        h1(children: [text("Sign in")]),
        field("email", "Email", InputKind.Email, email),
        field("password", "Password", InputKind.Password, password),
    ]
    if not error.get().is_empty() {
        parts.push(p(id: "error", children: [text(error.get())]))
    }
    parts.push(button(id: "continue", on_click: submit, children: [text("Continue")]))
    form(id: "login", on_key: press => {
        if press.key == "Enter" {
            submit()
            press.stop()
            press.prevent()
            return
        }
    }, children: parts)
}

fn main() {
    const app = test_app(title: "Sign in", styles: [login_styles], events: [
        Do.Focus(target: "#email"),
        Do.Key(key: "Enter"),
        Do.Type(target: "#email", text: "liam@mail.in"),
        Do.Type(target: "#password", text: "kavach123"),
        Do.Key(key: "Enter"),
    ])
    provide App = app {
        while app.wait() {
            app.show(login(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Signed in: liam@mail.in

Sign out
```

## form's on_submit runs for a click on its submit button and for Enter in its field, so the check is written once; an if in the list literal shows the message.

```kavach
use roop
use roop.{InputKind, form, p, input, button, text, use_state, test_app, Do, App}

fn login() -> roop.Node {
    const email = use_state("")
    const error = use_state("")
    const user = use_state("")
    if not user.get().is_empty() {
        return p(children: [text(`Signed in: {user.get()}`)])
    }
    const submit = () => {
        if email.get().contains("@") {
            error.set("")
            user.set(email.get())
        } else {
            error.set("Enter your email")
        }
    }
    form(id: "login", on_submit: submit, children: [
        input(id: "email", kind: InputKind.Email, label: "Email", value: email.get(), on_input: typed => email.set(typed)),
        if not error.get().is_empty() { p(id: "error", role: roop.Role.Alert, children: [text(error.get())]) },
        button(id: "continue", children: [text("Continue")]),
    ])
}

fn main() {
    const app = test_app(title: "Sign in", events: [Do.Click(target: "#continue"), Do.Type(target: "#email", text: "liam@mail.in"), Do.Key(key: "Enter")])
    let shown = ""
    provide App = app {
        while app.wait() {
            app.show(login(key: "root"))
            if app.text() != shown {
                shown = app.text()
                print(shown)
            }
        }
    }
}
```

It prints:

```text
Continue
Enter your email

Continue
Signed in: liam@mail.in
```

## The forgot-password form: after typing an email, a screen reader finds the named field with its value and an enabled Send link button.

```kavach
use roop
use roop.{InputKind, div, p, input, button, text, use_state, test_app, Do, App}

fn reset_form() -> roop.Node {
    const email = use_state("")
    const sent = use_state(false)
    if sent.get() {
        return p(children: [text(`Sent to {email.get()}`)])
    }
    div(children: [
        p(children: [text("We will email you a link.")]),
        input(id: "email", kind: InputKind.Email, label: "Email", value: email.get(), on_input: v => email.set(v)),
        button(id: "send", disabled: email.get().is_empty(), on_click: () => sent.set(true), children: [text("Send link")]),
    ])
}

fn main() {
    const app = test_app(title: "Reset password", events: [Do.Type(target: "#email", text: "liam@mail.in")])
    provide App = app {
        while app.wait() {
            app.show(reset_form(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Reset password"
  paragraph
    text "We will email you a link."
  textbox "Email" focused value="liam@mail.in"
  button "Send link"
```

## Clicking Send link replaces the forgot-password form with a note naming the email it was sent to.

```kavach
use roop
use roop.{InputKind, div, p, input, button, text, use_state, test_app, Do, App}

fn reset_form() -> roop.Node {
    const email = use_state("")
    const sent = use_state(false)
    if sent.get() {
        return p(children: [text(`Sent to {email.get()}`)])
    }
    div(children: [
        p(children: [text("We will email you a link.")]),
        input(id: "email", kind: InputKind.Email, label: "Email", value: email.get(), on_input: v => email.set(v)),
        button(id: "send", disabled: email.get().is_empty(), on_click: () => sent.set(true), children: [text("Send link")]),
    ])
}

fn main() {
    const app = test_app(title: "Reset password", events: [Do.Type(target: "#email", text: "liam@mail.in"), Do.Click(target: "#send")])
    provide App = app {
        while app.wait() {
            app.show(reset_form(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Reset password"
  paragraph
    text "Sent to liam@mail.in"
```

## Continue signs in; Sign out clears both fields and brings the empty form back.

```kavach
use roop
use roop.{InputKind, form, div, h1, p, label, input, button, text, sheet, use_state, test_app, Do, App}

const login_styles = sheet".field { display: flex; flex-direction: column }"

fn field(id: String, caption: String, kind: InputKind, value: roop.State<String>) -> roop.Node {
    div(class: "field", children: [
        label(for_id: id, children: [text(caption)]),
        input(id: id, kind: kind, value: value.get(), on_input: v => value.set(v)),
    ])
}

fn login() -> roop.Node {
    const email = use_state("")
    const password = use_state("")
    const user = use_state("")
    if not user.get().is_empty() {
        const sign_out = () => {
            user.set("")
            email.set("")
            password.set("")
        }
        return div(children: [
            p(children: [text(`Signed in: {user.get()}`)]),
            button(id: "sign-out", on_click: sign_out, children: [text("Sign out")]),
        ])
    }
    const submit = () => {
        if email.get().contains("@") and password.get().len() >= 8 {
            user.set(email.get())
        }
    }
    form(id: "login", children: [
        h1(children: [text("Sign in")]),
        field("email", "Email", InputKind.Email, email),
        field("password", "Password", InputKind.Password, password),
        button(id: "continue", on_click: submit, children: [text("Continue")]),
    ])
}

fn main() {
    const app = test_app(title: "Sign in", styles: [login_styles], events: [
        Do.Type(target: "#email", text: "liam@mail.in"),
        Do.Type(target: "#password", text: "kavach123"),
        Do.Click(target: "#continue"),
        Do.Click(target: "#sign-out"),
    ])
    provide App = app {
        while app.wait() {
            app.show(login(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Sign in
Email
Password
Continue
```

More: [Login form, part 2](login-form-2.md).
