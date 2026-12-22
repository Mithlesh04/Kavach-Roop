# Theme provide

A theme passed down with Kavach's `provide Theme = … { … }` (React's context): a component deep inside reads `Theme.current()` and falls back with `??` when nothing is provided. The theme picks a class, and the cases check the class's colour with `app.style`, which gives what a browser's `getComputedStyle` gives. API [4.8](../api/04-state-and-hooks.md#48-provided-values), [9.3](../api/09-testing.md#93-dumps); Kavach spec 3.12.

## With nothing provided, Theme.current() is none and the title takes the light fallback; the root keeps no state, so it takes no key.

```kavach
use roop
use roop.{h1, text, sheet, test_app}

type Theme {
    dark: Bool
}

const theme_styles = sheet".title { color: #111111 } .title-dark { color: #eeeeee }"

fn page_title(words: String) -> roop.Node {
    const theme = Theme.current() ?? Theme(dark: false)
    h1(id: "title", class: if theme.dark { "title-dark" } else { "title" }, children: [text(words)])
}

fn main() {
    const app = test_app(title: "Mail", styles: [theme_styles])
    while app.wait() {
        app.show(page_title("Inbox"))
    }
    print(app.style("#title", "color"))
}
```

It prints:

```text
rgb(17, 17, 17)
```

## An inner provide for the sidebar hides the outer one inside its block only, so the sidebar's title is dark while the main title stays light.

```kavach
use roop
use roop.{div, h1, text, sheet, test_app}

type Theme {
    dark: Bool
}

const theme_styles = sheet".title { color: #111111 } .title-dark { color: #eeeeee }"

fn heading(id: String, words: String) -> roop.Node {
    const theme = Theme.current() ?? Theme(dark: false)
    h1(id: id, class: if theme.dark { "title-dark" } else { "title" }, children: [text(words)])
}

fn layout() -> roop.Node {
    provide Theme = Theme(dark: false) {
        div(children: [
            heading("main-title", "Inbox"),
            provide Theme = Theme(dark: true) {
                heading("side-title", "Folders")
            },
        ])
    }
}

fn main() {
    const app = test_app(title: "Mail", styles: [theme_styles])
    while app.wait() {
        app.show(layout())
    }
    print(app.style("#main-title", "color"))
    print(app.style("#side-title", "color"))
}
```

It prints:

```text
rgb(17, 17, 17)
rgb(238, 238, 238)
```

## provide may wrap the show call in main itself, so the whole window is rendered dark.

```kavach
use roop
use roop.{h1, text, sheet, test_app}

type Theme {
    dark: Bool
}

const theme_styles = sheet".title { color: #111111 } .title-dark { color: #eeeeee }"

fn page_title(words: String) -> roop.Node {
    const theme = Theme.current() ?? Theme(dark: false)
    h1(id: "title", class: if theme.dark { "title-dark" } else { "title" }, children: [text(words)])
}

fn main() {
    const app = test_app(title: "Mail", styles: [theme_styles])
    while app.wait() {
        provide Theme = Theme(dark: true) {
            app.show(page_title("Inbox"))
        }
    }
    print(app.style("#title", "color"))
}
```

It prints:

```text
rgb(238, 238, 238)
```

## The provided theme comes from roop.prefs(), so when the system turns dark the next render passes a dark theme down.

```kavach
use roop
use roop.{h1, text, sheet, test_app, Do, App}

type Theme {
    dark: Bool
}

const theme_styles = sheet".title { color: #111111 } .title-dark { color: #eeeeee }"

fn page_title(words: String) -> roop.Node {
    const theme = Theme.current() ?? Theme(dark: false)
    h1(id: "title", class: if theme.dark { "title-dark" } else { "title" }, children: [text(words)])
}

fn main() {
    const app = test_app(title: "Mail", styles: [theme_styles], events: [Do.Prefs(prefs: roop.Prefs(dark: true))])
    provide App = app {
        while app.wait() {
            provide Theme = Theme(dark: roop.prefs().dark) {
                app.show(page_title("Inbox"))
            }
            print(app.style("#title", "color"))
        }
    }
}
```

It prints:

```text
rgb(17, 17, 17)
rgb(238, 238, 238)
```

## A Dark mode button flips a state, and provide passes the theme down to a title that reads Theme.current(), with no theme parameter in between.

```kavach
use roop
use roop.{div, h1, button, text, sheet, use_state, test_app, Do, App}

type Theme {
    dark: Bool
}

const theme_styles = sheet".title { color: #111111 } .title-dark { color: #eeeeee }"

fn page_title(words: String) -> roop.Node {
    const theme = Theme.current() ?? Theme(dark: false)
    h1(id: "title", class: if theme.dark { "title-dark" } else { "title" }, children: [text(words)])
}

fn header() -> roop.Node {
    div(children: [page_title("Inbox")])
}

fn app_root() -> roop.Node {
    const dark = use_state(false)
    provide Theme = Theme(dark: dark.get()) {
        div(children: [
            header(),
            button(id: "toggle", on_click: () => dark.update(d => not d), children: [text("Dark mode")]),
        ])
    }
}

fn main() {
    const app = test_app(title: "Mail", styles: [theme_styles], events: [Do.Click(target: "#toggle")])
    provide App = app {
        while app.wait() {
            app.show(app_root(key: "root"))
            print(app.style("#title", "color"))
        }
    }
}
```

It prints:

```text
rgb(17, 17, 17)
rgb(238, 238, 238)
```
