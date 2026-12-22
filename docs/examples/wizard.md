# Wizard

A form in steps, with Back, Next and Finish. The step number and every answer live in the wizard's own state, so a step that leaves the tree loses nothing; the step's view is built with `if` before it is given to the element. API [1.4](../api/01-elements.md#14-children), [4.3](../api/04-state-and-hooks.md#43-use_state), [5.3](../api/05-events-and-input.md#53-form-controls).

## The wizard keeps all its answers in one record in one use_state, and each step changes its own field with `with`.

```kavach
use roop
use roop.{div, p, label, input, button, text, sheet, use_state, test_app, Do, App}

type Answers {
    name: String = ""
    city: String = ""
}

const wizard_styles = sheet".nav { display: flex; gap: 8px }"

fn signup() -> roop.Node {
    const step = use_state(1)
    const answers = use_state(Answers())
    const now = answers.get()
    let body = [p(id: "step", children: [text(`Step {step.get()} of 3`)])]
    if step.get() == 1 {
        body.push(label(for_id: "name", children: [text("Your name")]))
        body.push(input(id: "name", value: now.name, on_input: v => answers.update(a => a with { name: v })))
    } else if step.get() == 2 {
        body.push(label(for_id: "city", children: [text("Your city")]))
        body.push(input(id: "city", value: now.city, on_input: v => answers.update(a => a with { city: v })))
    } else {
        body.push(p(children: [text(`Name: {now.name}`)]))
        body.push(p(children: [text(`City: {now.city}`)]))
    }
    let nav: [roop.Node] = []
    if step.get() > 1 {
        nav.push(button(id: "back", on_click: () => step.update(s => s - 1), children: [text("Back")]))
    }
    if step.get() < 3 {
        nav.push(button(id: "next", on_click: () => step.update(s => s + 1), children: [text("Next")]))
    }
    body.push(div(class: "nav", children: nav))
    div(children: body)
}

fn main() {
    const app = test_app(title: "Sign up", styles: [wizard_styles], events: [
        Do.Type(target: "#name", text: "Anna"),
        Do.Click(target: "#next"),
        Do.Type(target: "#city", text: "Rome"),
        Do.Click(target: "#next"),
    ])
    provide App = app {
        while app.wait() {
            app.show(signup(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Step 3 of 3

Name: Anna

City: Rome

Back
```

## Going Back from the review to the plan step shows the plan picked before, as the answers live in the wizard's state, not in the steps.

```kavach
use roop
use roop.{InputKind, div, p, span, label, input, button, text, sheet, use_state, test_app, Do, App}

type Plan = Free | Pro

const wizard_styles = sheet".nav { display: flex; gap: 8px }"

fn plan_radio(choice: Plan, plan: roop.State<Plan>) -> roop.Node {
    div(children: [
        input(
            id: `plan-{choice.name().lower()}`,
            kind: InputKind.Radio,
            name: "plan",
            label: choice.name(),
            checked: plan.get() == choice,
            on_change: change => {
                if change.checked {
                    plan.set(choice)
                }
            },
        ),
        span(children: [text(choice.name())]),
    ])
}

fn signup() -> roop.Node {
    const step = use_state(1)
    const name = use_state("")
    const plan = use_state(Plan.Free)
    let body = [p(id: "step", children: [text(`Step {step.get()} of 3`)])]
    if step.get() == 1 {
        body.push(label(for_id: "name", children: [text("Your name")]))
        body.push(input(id: "name", value: name.get(), on_input: v => name.set(v)))
    } else if step.get() == 2 {
        body.push(plan_radio(Plan.Free, plan))
        body.push(plan_radio(Plan.Pro, plan))
    } else {
        body.push(p(children: [text(`Name: {name.get()}`)]))
        body.push(p(children: [text(`Plan: {plan.get()}`)]))
    }
    let nav: [roop.Node] = []
    if step.get() > 1 {
        nav.push(button(id: "back", on_click: () => step.update(s => s - 1), children: [text("Back")]))
    }
    if step.get() < 3 {
        nav.push(button(id: "next", on_click: () => step.update(s => s + 1), children: [text("Next")]))
    }
    body.push(div(class: "nav", children: nav))
    div(children: body)
}

fn main() {
    const app = test_app(title: "Sign up", styles: [wizard_styles], events: [
        Do.Type(target: "#name", text: "Anna"),
        Do.Click(target: "#next"),
        Do.Click(target: "#plan-pro"),
        Do.Click(target: "#next"),
        Do.Click(target: "#back"),
        Do.Click(target: "#plan-pro"),
    ])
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
  paragraph
    text "Step 2 of 3"
  radio "Free"
  text "Free"
  radio "Pro" focused checked
  text "Pro"
  button "Back"
  button "Next"
```

## Finish on the review step replaces the wizard with a welcome that uses the name typed on step 1.

```kavach
use roop
use roop.{div, p, label, input, button, text, sheet, use_state, test_app, Do, App}

const wizard_styles = sheet".nav { display: flex; gap: 8px }"

fn signup() -> roop.Node {
    const step = use_state(1)
    const name = use_state("")
    const done = use_state(false)
    if done.get() {
        return p(children: [text(`Welcome, {name.get()}!`)])
    }
    let body = [p(id: "step", children: [text(`Step {step.get()} of 2`)])]
    let nav: [roop.Node] = []
    if step.get() == 1 {
        body.push(label(for_id: "name", children: [text("Your name")]))
        body.push(input(id: "name", value: name.get(), on_input: v => name.set(v)))
        nav.push(button(id: "next", disabled: name.get().trim().is_empty(), on_click: () => step.set(2), children: [text("Next")]))
    } else {
        body.push(p(children: [text(`Name: {name.get()}`)]))
        nav.push(button(id: "back", on_click: () => step.set(1), children: [text("Back")]))
        nav.push(button(id: "finish", on_click: () => done.set(true), children: [text("Finish")]))
    }
    body.push(div(class: "nav", children: nav))
    div(children: body)
}

fn main() {
    const app = test_app(title: "Sign up", styles: [wizard_styles], events: [
        Do.Type(target: "#name", text: "Anna"),
        Do.Click(target: "#next"),
        Do.Click(target: "#finish"),
    ])
    provide App = app {
        while app.wait() {
            app.show(signup(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Welcome, Anna!
```

## On the first step Next is disabled while the name is empty, so clicking it stays on step 1.

```kavach
use roop
use roop.{div, p, label, input, button, text, sheet, use_state, test_app, Do, App}

const wizard_styles = sheet".nav { display: flex; gap: 8px }"

fn signup() -> roop.Node {
    const step = use_state(1)
    const name = use_state("")
    let body = [p(id: "step", children: [text(`Step {step.get()} of 3`)])]
    if step.get() == 1 {
        body.push(label(for_id: "name", children: [text("Your name")]))
        body.push(input(id: "name", value: name.get(), on_input: v => name.set(v)))
    }
    const blocked = step.get() == 1 and name.get().trim().is_empty()
    body.push(div(class: "nav", children: [
        button(id: "next", disabled: blocked, on_click: () => step.update(s => s + 1), children: [text("Next")]),
    ]))
    div(children: body)
}

fn main() {
    const app = test_app(title: "Sign up", styles: [wizard_styles], events: [Do.Click(target: "#next")])
    provide App = app {
        while app.wait() {
            app.show(signup(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Step 1 of 3

Your name
Next
```

## A sign-up wizard in three steps (a name, a plan, a review), with Next and Back; the review shows both answers.

```kavach
use roop
use roop.{InputKind, div, p, span, label, input, button, text, sheet, use_state, test_app, Do, App}

type Plan = Free | Pro

const wizard_styles = sheet".nav { display: flex; gap: 8px }"

fn plan_radio(choice: Plan, plan: roop.State<Plan>) -> roop.Node {
    div(children: [
        input(
            id: `plan-{choice.name().lower()}`,
            kind: InputKind.Radio,
            name: "plan",
            label: choice.name(),
            checked: plan.get() == choice,
            on_change: change => {
                if change.checked {
                    plan.set(choice)
                }
            },
        ),
        span(children: [text(choice.name())]),
    ])
}

fn signup() -> roop.Node {
    const step = use_state(1)
    const name = use_state("")
    const plan = use_state(Plan.Free)
    const done = use_state(false)
    if done.get() {
        return p(children: [text(`Welcome, {name.get()}!`)])
    }
    let body = [p(id: "step", children: [text(`Step {step.get()} of 3`)])]
    if step.get() == 1 {
        body.push(label(for_id: "name", children: [text("Your name")]))
        body.push(input(id: "name", value: name.get(), on_input: v => name.set(v)))
    } else if step.get() == 2 {
        body.push(plan_radio(Plan.Free, plan))
        body.push(plan_radio(Plan.Pro, plan))
    } else {
        body.push(p(children: [text(`Name: {name.get()}`)]))
        body.push(p(children: [text(`Plan: {plan.get()}`)]))
    }
    let nav: [roop.Node] = []
    if step.get() > 1 {
        nav.push(button(id: "back", on_click: () => step.update(s => s - 1), children: [text("Back")]))
    }
    if step.get() < 3 {
        const blocked = step.get() == 1 and name.get().trim().is_empty()
        nav.push(button(id: "next", disabled: blocked, on_click: () => step.update(s => s + 1), children: [text("Next")]))
    } else {
        nav.push(button(id: "finish", on_click: () => done.set(true), children: [text("Finish")]))
    }
    body.push(div(class: "nav", children: nav))
    div(children: body)
}

fn main() {
    const app = test_app(title: "Sign up", styles: [wizard_styles], events: [
        Do.Type(target: "#name", text: "Anna"),
        Do.Click(target: "#next"),
        Do.Click(target: "#plan-pro"),
        Do.Click(target: "#next"),
    ])
    provide App = app {
        while app.wait() {
            app.show(signup(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Step 3 of 3

Name: Anna

Plan: Pro

Back
Finish
```
