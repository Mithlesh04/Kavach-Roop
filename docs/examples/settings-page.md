# Settings page

A settings page: checkboxes, radios that share a `name`, a range slider, and a theme that follows the system's dark mode through `roop.prefs()` unless the person picks one. Each control is controlled: it shows the value state gives it. API [5.3](../api/05-events-and-input.md#53-form-controls), [6.6](../api/06-app-and-desktop.md#66-system-settings), [9.2](../api/09-testing.md#92-scripted-events-do).

## With the theme set to Use system, the page reads roop.prefs(); when the system turns dark, the page renders again dark.

```kavach
use roop
use roop.{InputKind, div, p, span, input, text, sheet, use_state, test_app, Do, App}

type ThemeChoice = System | Light | Dark

const page_styles = sheet".page { color: #111111 } .dark { color: #eeeeee }"

fn theme_radio(choice: ThemeChoice, caption: String, current: roop.State<ThemeChoice>) -> roop.Node {
    div(children: [
        input(
            id: `theme-{choice.name().lower()}`,
            kind: InputKind.Radio,
            name: "theme",
            label: caption,
            checked: current.get() == choice,
            on_change: change => {
                if change.checked {
                    current.set(choice)
                }
            },
        ),
        span(children: [text(caption)]),
    ])
}

fn theme_setting() -> roop.Node {
    const choice = use_state(ThemeChoice.System)
    const dark = match choice.get() {
        ThemeChoice.System => roop.prefs().dark,
        ThemeChoice.Light => false,
        ThemeChoice.Dark => true,
    }
    div(id: "page", class: if dark { "page dark" } else { "page" }, children: [
        theme_radio(ThemeChoice.System, "Use system", choice),
        theme_radio(ThemeChoice.Light, "Light", choice),
        theme_radio(ThemeChoice.Dark, "Dark", choice),
        p(children: [text(if dark { "Theme: dark" } else { "Theme: light" })]),
    ])
}

fn main() {
    const app = test_app(title: "Settings", styles: [page_styles], events: [Do.Prefs(prefs: roop.Prefs(dark: true))])
    provide App = app {
        while app.wait() {
            app.show(theme_setting(key: "root"))
            print(app.text())
            print(app.style("#page", "color"))
        }
    }
}
```

It prints:

```text
Use system
Light
Dark

Theme: light
rgb(17, 17, 17)
Use system
Light
Dark

Theme: dark
rgb(238, 238, 238)
```

## The system is dark, but picking Light makes the page light; the choice wins over roop.prefs().

```kavach
use roop
use roop.{InputKind, div, p, span, input, text, sheet, use_state, test_app, Do, App}

type ThemeChoice = System | Light | Dark

const page_styles = sheet".page { color: #111111 } .dark { color: #eeeeee }"

fn theme_radio(choice: ThemeChoice, caption: String, current: roop.State<ThemeChoice>) -> roop.Node {
    div(children: [
        input(
            id: `theme-{choice.name().lower()}`,
            kind: InputKind.Radio,
            name: "theme",
            label: caption,
            checked: current.get() == choice,
            on_change: change => {
                if change.checked {
                    current.set(choice)
                }
            },
        ),
        span(children: [text(caption)]),
    ])
}

fn theme_setting() -> roop.Node {
    const choice = use_state(ThemeChoice.System)
    const dark = match choice.get() {
        ThemeChoice.System => roop.prefs().dark,
        ThemeChoice.Light => false,
        ThemeChoice.Dark => true,
    }
    div(id: "page", class: if dark { "page dark" } else { "page" }, children: [
        theme_radio(ThemeChoice.System, "Use system", choice),
        theme_radio(ThemeChoice.Light, "Light", choice),
        theme_radio(ThemeChoice.Dark, "Dark", choice),
        p(children: [text(if dark { "Theme: dark" } else { "Theme: light" })]),
    ])
}

fn main() {
    const app = test_app(title: "Settings", styles: [page_styles], prefs: roop.Prefs(dark: true), events: [Do.Click(target: "#theme-light")])
    provide App = app {
        while app.wait() {
            app.show(theme_setting(key: "root"))
        }
    }
    print(app.text())
    print(app.style("#page", "color"))
}
```

It prints:

```text
Use system
Light
Dark

Theme: light
rgb(17, 17, 17)
```

## A language picker: a select with one option per language, made with a for in the list literal; picking Hindi calls on_change, and an effect saves the new choice.

```kavach
use roop
use roop.{div, select, option, text, use_state, use_effect, test_app, Do, App}

type Language {
    code: String
    name: String
}

const languages = [
    Language(code: "en", name: "English"),
    Language(code: "hi", name: "Hindi"),
    Language(code: "ta", name: "Tamil"),
]

fn language_setting() -> roop.Node {
    const code = use_state("en")
    use_effect(code.get(), picked => print(`saved language {picked}`))
    div(children: [
        select(id: "language", label: "Language", value: code.get(), on_change: change => code.set(change.value), children: [
            for l in languages { option(value: l.code, children: [text(l.name)]) },
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Settings", events: [Do.Select(target: "#language", value: "hi")])
    provide App = app {
        while app.wait() {
            app.show(language_setting(key: "root"))
        }
    }
}
```

It prints:

```text
saved language en
saved language hi
```

## Three notification checkboxes, each a controlled value; two clicks turn Push alerts on and Email updates off.

```kavach
use roop
use roop.{InputKind, div, span, input, text, use_state, test_app, Do, App}

fn option_row(id: String, caption: String, value: roop.State<Bool>) -> roop.Node {
    div(children: [
        input(id: id, kind: InputKind.Checkbox, label: caption, checked: value.get(), on_change: change => value.set(change.checked)),
        span(children: [text(caption)]),
    ])
}

fn notifications() -> roop.Node {
    const email_updates = use_state(true)
    const push_alerts = use_state(false)
    const digest = use_state(false)
    div(children: [
        option_row("email-updates", "Email updates", email_updates),
        option_row("push-alerts", "Push alerts", push_alerts),
        option_row("digest", "Weekly digest", digest),
    ])
}

fn main() {
    const app = test_app(title: "Settings", events: [Do.Click(target: "#push-alerts"), Do.Click(target: "#email-updates")])
    provide App = app {
        while app.wait() {
            app.show(notifications(key: "root"))
        }
    }
    print(app.a11y())
}
```

It prints:

```text
window "Settings"
  checkbox "Email updates" focused
  text "Email updates"
  checkbox "Push alerts" checked
  text "Push alerts"
  checkbox "Weekly digest"
  text "Weekly digest"
```

## Text size radios share one name; picking Large checks it alone and sets the preview's font size through style(...).

```kavach
use roop
use roop.{InputKind, div, p, span, input, text, style, px, use_state, test_app, Do, App}

fn size_radio(size_px: Int, caption: String, size: roop.State<Int>) -> roop.Node {
    div(children: [
        input(
            id: `size-{size_px}`,
            kind: InputKind.Radio,
            name: "text-size",
            label: caption,
            checked: size.get() == size_px,
            on_change: change => {
                if change.checked {
                    size.set(size_px)
                }
            },
        ),
        span(children: [text(caption)]),
    ])
}

fn text_size() -> roop.Node {
    const size = use_state(16)
    div(children: [
        size_radio(14, "Small", size),
        size_radio(16, "Medium", size),
        size_radio(20, "Large", size),
        p(id: "preview", style: style(font_size: px(Float(size.get()))), children: [text("Preview")]),
    ])
}

fn main() {
    const app = test_app(title: "Settings", events: [Do.Click(target: "#size-20")])
    provide App = app {
        while app.wait() {
            app.show(text_size(key: "root"))
        }
    }
    print(app.a11y())
    print(app.style("#preview", "font-size"))
}
```

It prints:

```text
window "Settings"
  radio "Small"
  text "Small"
  radio "Medium"
  text "Medium"
  radio "Large" focused checked
  text "Large"
  paragraph
    text "Preview"
20px
```

## A volume slider (a range input) moves one step per arrow key, as on the web; its value is a String, as HTML's is.

```kavach
use roop
use roop.{InputKind, div, p, input, text, use_state, test_app, Do, App}

fn volume() -> roop.Node {
    const level = use_state("50")
    div(children: [
        input(id: "volume", kind: InputKind.Range, label: "Volume", min: 0.0, max: 100.0, step: 10.0, value: level.get(), on_input: moved => level.set(moved)),
        p(children: [text(`Volume: {level.get()}`)]),
    ])
}

fn main() {
    const app = test_app(title: "Settings", events: [Do.Focus(target: "#volume"), Do.Key(key: "ArrowRight"), Do.Key(key: "ArrowRight")])
    provide App = app {
        while app.wait() {
            app.show(volume(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Volume: 70
```
