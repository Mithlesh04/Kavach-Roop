# Chat view

A chat: a list of messages, a field named `Message` and a Send button in a flex row; Enter in the field also sends. The list is a list of records in state, so a sent message joins it with `+`. API [1.2](../api/01-elements.md#12-text), [4.3](../api/04-state-and-hooks.md#43-use_state), [5.2](../api/05-events-and-input.md#52-the-order-events-go-in), [5.3](../api/05-events-and-input.md#53-form-controls).

## Send with an empty field sends nothing: no message joins the list.

```kavach
use roop
use roop.{div, p, input, button, text, sheet, use_state, test_app, Do, App}

type Message {
    id: Int
    sender: String
    body: String
}

const chat_styles = sheet".composer { display: flex; gap: 8px }"

fn chat() -> roop.Node {
    const messages = use_state([Message(id: 1, sender: "Liam", body: "Lunch?")])
    const draft = use_state("")
    const send = () => {
        const body = draft.get().trim()
        if body.is_empty() {
            return
        }
        messages.update(all => all + [Message(id: all.len() + 1, sender: "Me", body: body)])
        draft.set("")
    }
    div(children: [
        div(id: "messages", children: messages.get().map(m => p(id: `message-{m.id}`, children: [text(`{m.sender}: {m.body}`)]))),
        div(class: "composer", children: [
            input(id: "draft", label: "Message", value: draft.get(), on_input: v => draft.set(v)),
            button(id: "send", on_click: send, children: [text("Send")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Chat", styles: [chat_styles], events: [Do.Click(target: "#send"), Do.Click(target: "#send")])
    provide App = app {
        while app.wait() {
            app.show(chat(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Liam: Lunch?

Send
```

## A message that looks like markup is shown as the characters typed, since text is never read as markup.

```kavach
use roop
use roop.{div, p, input, button, text, sheet, use_state, test_app, Do, App}

const chat_styles = sheet".composer { display: flex; gap: 8px }"

fn chat() -> roop.Node {
    const messages = use_state<[String]>([])
    const draft = use_state("")
    const send = () => {
        messages.update(all => all + [draft.get()])
        draft.set("")
    }
    div(children: [
        div(id: "messages", children: messages.get().map(m => p(children: [text(`Me: {m}`)]))),
        div(class: "composer", children: [
            input(id: "draft", label: "Message", value: draft.get(), on_input: v => draft.set(v)),
            button(id: "send", on_click: send, children: [text("Send")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Chat", styles: [chat_styles], events: [Do.Type(target: "#draft", text: "<b>hi</b>"), Do.Click(target: "#send")])
    provide App = app {
        while app.wait() {
            app.show(chat(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Me: <b>hi</b>

Send
```

## A chat kept at its newest message: the form's on_submit sends on Enter, and an effect on the message count calls roop.scroll_into_view.

```kavach
use roop
use roop.{div, p, form, input, text, sheet, use_state, use_effect, test_app, Do, App}

type Message {
    id: Int
    sender: String
    body: String
}

const chat_styles = sheet"#messages { height: 48px; overflow: auto } p { margin: 0 }"

fn chat() -> roop.Node {
    const messages = use_state([
        Message(id: 1, sender: "Liam", body: "Lunch?"),
        Message(id: 2, sender: "Me", body: "Where?"),
        Message(id: 3, sender: "Liam", body: "Cafe"),
    ])
    const draft = use_state("")
    use_effect(messages.get().len(), count => {
        const _ = roop.scroll_into_view(`message-{count}`)
    })
    const send = () => {
        const body = draft.get().trim()
        if not body.is_empty() {
            messages.update(all => all + [Message(id: all.len() + 1, sender: "Me", body: body)])
            draft.set("")
        }
    }
    div(children: [
        div(id: "messages", children: [
            for m in messages.get() {
                p(id: `message-{m.id}`, children: [text(`{m.sender}: {m.body}`)])
            },
        ]),
        form(id: "composer", on_submit: send, children: [
            input(id: "draft", label: "Message", value: draft.get(), on_input: typed => draft.set(typed)),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Chat", styles: [chat_styles], events: [Do.Type(target: "#draft", text: "Yes"), Do.Key(key: "Enter")])
    provide App = app {
        while app.wait() {
            app.show(chat(key: "root"))
        }
    }
    print(app.box("#message-4").y)
    print(app.box("#message-1").y)
}
```

It prints:

```text
32.0
-16.0
```

## Two messages sent with the Send button come in the order they were sent, the newest at the bottom.

```kavach
use roop
use roop.{div, p, input, button, text, sheet, use_state, test_app, Do, App}

type Message {
    id: Int
    sender: String
    body: String
}

const chat_styles = sheet".composer { display: flex; gap: 8px }"

fn chat() -> roop.Node {
    const messages = use_state([Message(id: 1, sender: "Liam", body: "Lunch?")])
    const draft = use_state("")
    const send = () => {
        const body = draft.get().trim()
        if body.is_empty() {
            return
        }
        messages.update(all => all + [Message(id: all.len() + 1, sender: "Me", body: body)])
        draft.set("")
    }
    div(children: [
        div(id: "messages", children: messages.get().map(m => p(id: `message-{m.id}`, children: [text(`{m.sender}: {m.body}`)]))),
        div(class: "composer", children: [
            input(id: "draft", label: "Message", value: draft.get(), on_input: v => draft.set(v)),
            button(id: "send", on_click: send, children: [text("Send")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Chat", styles: [chat_styles], events: [
        Do.Type(target: "#draft", text: "Yes"),
        Do.Click(target: "#send"),
        Do.Type(target: "#draft", text: "At 1 pm?"),
        Do.Click(target: "#send"),
    ])
    provide App = app {
        while app.wait() {
            app.show(chat(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Liam: Lunch?

Me: Yes

Me: At 1 pm?

Send
```

## A chat view: Enter in the message field sends the trimmed text, which joins the list below the earlier messages, and the field empties.

```kavach
use roop
use roop.{div, p, input, button, text, sheet, use_state, test_app, Do, App}

type Message {
    id: Int
    sender: String
    body: String
}

const chat_styles = sheet".composer { display: flex; gap: 8px }"

fn chat() -> roop.Node {
    const messages = use_state([Message(id: 1, sender: "Liam", body: "Lunch?")])
    const draft = use_state("")
    const send = () => {
        const body = draft.get().trim()
        if body.is_empty() {
            return
        }
        messages.update(all => all + [Message(id: all.len() + 1, sender: "Me", body: body)])
        draft.set("")
    }
    div(children: [
        div(id: "messages", children: messages.get().map(m => p(id: `message-{m.id}`, children: [text(`{m.sender}: {m.body}`)]))),
        div(class: "composer", children: [
            input(
                id: "draft",
                label: "Message",
                value: draft.get(),
                on_input: v => draft.set(v),
                on_key: press => {
                    if press.key == "Enter" {
                        send()
                        press.stop()
                        press.prevent()
                        return
                    }
                },
            ),
            button(id: "send", on_click: send, children: [text("Send")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Chat", styles: [chat_styles], events: [Do.Type(target: "#draft", text: "Yes, 1 pm"), Do.Key(key: "Enter")])
    provide App = app {
        while app.wait() {
            app.show(chat(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Liam: Lunch?

Me: Yes, 1 pm

Send
```
