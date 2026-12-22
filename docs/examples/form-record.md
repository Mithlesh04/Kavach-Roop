# Form record

A form with many fields kept as one record: one `use_state(Profile())`, each field's `on_input` writing its own part with `d with { city: v }`, Save keeping a copy, and Reset writing the type's defaults back. The same `with` makes component props from a base record, since roop has no spread syntax (API 1.5). API [1.5](../api/01-elements.md#15-components), [4.3](../api/04-state-and-hooks.md#43-use_state); Kavach spec 2.4.

## A button component takes one props record; the other buttons are made from a base with `with`, so each changes only what differs.

```kavach
use roop
use roop.{div, button, text, sheet, test_app, Do}

type ButtonProps {
    id: String
    label: String
    kind: String = "primary"
    disabled: Bool = false
}

const button_styles = sheet".btn { padding: 4px 8px } .btn-primary { color: white; background: #2563eb } .btn-danger { color: white; background: #dc2626 }"

fn fancy_button(props: ButtonProps, on_click: fn()) -> roop.Node {
    button(id: props.id, class: `btn btn-{props.kind}`, disabled: props.disabled, on_click: on_click, children: [text(props.label)])
}

fn actions() -> roop.Node {
    const base = ButtonProps(id: "save", label: "Save")
    div(children: [
        fancy_button(base, () => print("saving")),
        fancy_button(base with { id: "delete", label: "Delete", kind: "danger" }, () => print("deleting")),
        fancy_button(base with { id: "archive", label: "Archive", disabled: true }, () => print("archiving")),
    ])
}

fn main() {
    const app = test_app(title: "Actions", styles: [button_styles], events: [Do.Click(target: "#delete")])
    while app.wait() {
        app.show(actions())
    }
    print(app.a11y())
}
```

It prints:

```text
deleting
window "Actions"
  button "Save"
  button "Delete" focused
  button "Archive" disabled
```

## A profile form keeps all its fields in one record in one use_state; each field changes its own part with `with`, and Save shows what was saved.

```kavach
use roop
use roop.{InputKind, form, div, p, label, input, button, text, sheet, use_state, test_app, Do, App}

type Profile {
    name: String = ""
    city: String = ""
    phone: String = ""
    newsletter: Bool = false
}

const form_styles = sheet".field { display: flex; flex-direction: column } .actions { display: flex; gap: 8px }"

fn text_field(id: String, caption: String, value: String, on_input: fn(String)) -> roop.Node {
    div(class: "field", children: [
        label(for_id: id, children: [text(caption)]),
        input(id: id, value: value, on_input: on_input),
    ])
}

fn summary(saved: Profile) -> roop.Node {
    const phone = if saved.phone.is_empty() { "-" } else { saved.phone }
    const newsletter = if saved.newsletter { "yes" } else { "no" }
    div(children: [
        p(children: [text(`Saved: {saved.name}`)]),
        p(children: [text(`City: {saved.city}`)]),
        p(children: [text(`Phone: {phone}`)]),
        p(children: [text(`Newsletter: {newsletter}`)]),
    ])
}

fn profile_form() -> roop.Node {
    const draft = use_state(Profile())
    const saved = use_state<Profile?>(none)
    if let done = saved.get() {
        return summary(done)
    }
    const now = draft.get()
    form(id: "profile", children: [
        text_field("name", "Name", now.name, v => draft.update(d => d with { name: v })),
        text_field("city", "City", now.city, v => draft.update(d => d with { city: v })),
        text_field("phone", "Phone", now.phone, v => draft.update(d => d with { phone: v })),
        div(children: [
            input(id: "newsletter", kind: InputKind.Checkbox, checked: now.newsletter, on_change: change => draft.update(d => d with { newsletter: change.checked })),
            label(for_id: "newsletter", children: [text("Newsletter")]),
        ]),
        div(class: "actions", children: [
            button(id: "save", on_click: () => saved.set(draft.get()), children: [text("Save")]),
            button(id: "reset", on_click: () => draft.set(Profile()), children: [text("Reset")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Profile", styles: [form_styles], events: [
        Do.Type(target: "#name", text: "Liam"),
        Do.Type(target: "#city", text: "Rome"),
        Do.Click(target: "#newsletter"),
        Do.Click(target: "#save"),
    ])
    provide App = app {
        while app.wait() {
            app.show(profile_form(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Saved: Liam

City: Rome

Phone: -

Newsletter: yes
```

## Reset sets the whole record back to the type's defaults in one write, so no field has a value any more.

```kavach
use roop
use roop.{InputKind, ButtonKind, form, div, label, input, button, text, sheet, use_state, test_app, Do, App}

type Profile {
    name: String = ""
    city: String = ""
    newsletter: Bool = false
}

const form_styles = sheet".field { display: flex; flex-direction: column } .actions { display: flex; gap: 8px }"

fn text_field(id: String, caption: String, value: String, on_input: fn(String)) -> roop.Node {
    div(class: "field", children: [
        label(for_id: id, children: [text(caption)]),
        input(id: id, value: value, on_input: on_input),
    ])
}

fn profile_form() -> roop.Node {
    const draft = use_state(Profile())
    const now = draft.get()
    form(id: "profile", on_submit: () => print(`saving {now.name}`), children: [
        text_field("name", "Name", now.name, v => draft.update(d => d with { name: v })),
        text_field("city", "City", now.city, v => draft.update(d => d with { city: v })),
        div(children: [
            input(id: "newsletter", kind: InputKind.Checkbox, checked: now.newsletter, on_change: change => draft.update(d => d with { newsletter: change.checked })),
            label(for_id: "newsletter", children: [text("Newsletter")]),
        ]),
        div(class: "actions", children: [
            button(id: "save", children: [text("Save")]),
            button(id: "reset", kind: ButtonKind.Button, on_click: () => draft.set(Profile()), children: [text("Reset")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Profile", styles: [form_styles], events: [
        Do.Type(target: "#name", text: "Liam"),
        Do.Type(target: "#city", text: "Rome"),
        Do.Click(target: "#reset"),
    ])
    provide App = app {
        while app.wait() {
            app.show(profile_form(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Profile"
  text "Name"
  textbox "Name"
  text "City"
  textbox "City"
  checkbox "Newsletter"
  text "Newsletter"
  button "Save"
  button "Reset" focused
```
