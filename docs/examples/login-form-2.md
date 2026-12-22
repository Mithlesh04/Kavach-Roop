# Login form, part 2

A sign-in form and its forgot-password form: fields named by `label(for_id:)`, controlled values (`value` and `on_input`), a check on submit with a message, Enter handled by the form's `on_key` (it bubbles up from the focused field), a disabled button, and a welcome view that replaces the form. API [4.3](../api/04-state-and-hooks.md#43-use_state), [5.2](../api/05-events-and-input.md#52-the-order-events-go-in), [5.3](../api/05-events-and-input.md#53-form-controls), [8.2](../api/08-accessibility.md#82-names).

## A sign-in form with labelled, controlled fields; Enter in the password field signs in, and the form gives way to a welcome.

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
