# The draft API

**Draft, not reviewed.** Every expected result in the test corpus comes from these pages or from the web standards they point to, never from running code. A maintainer settled the choices at the end of this page on 2026-12-09.

The package is called `roop` in code. `use roop` lets a program write `roop.Node`; `use roop.{div, p, button, use_state}` brings those names in directly. They are separate (Kavach spec 10.2): a program that writes both `roop.Node` and `div` needs both lines. An unused name, an imported one too, is a warning (code `unused`, Kavach spec 13.6), so a program imports exactly the names it uses. The examples in these pages leave the `use` lines out where they aren't the point.

`type` and `for` are Kavach keywords, so no argument is named so: HTML's `type` is `kind` (5.3), and `label`'s `for` is `for_id` (8.2).

| Page | Covers |
|---|---|
| [01-elements.md](01-elements.md) | Elements are functions; the attributes every element takes; children; components |
| [02-styles.md](02-styles.md) | Styles: the `css` and `tw` tags, style sheets, classes, the rule that every property behaves as on the web |
| [03-layout-and-text.md](03-layout-and-text.md) | Block, flex, grid and positioned layout; text; the test font |
| [04-state-and-hooks.md](04-state-and-hooks.md) | The render loop, `use_state` and the other hooks, timers (`use_interval`), keys, batching, unmounting |
| [05-events-and-input.md](05-events-and-input.md) | Handlers, the order events reach them, form controls, forms, `details` and `dialog`, focus, keyboard, text editing, IME, scrolling by code |
| [06-app-and-desktop.md](06-app-and-desktop.md) | Opening a window, several windows, menus, tray, dialogs, clipboard, drag and drop, system settings |
| [07-media.md](07-media.md) | Images, video, sound, canvas |
| [08-accessibility.md](08-accessibility.md) | Roles, names and states, and how they reach screen readers |
| [09-testing.md](09-testing.md) | The test app, scripted events, and the exact text of every dump the cases print |

## The design in six rules

1. **Elements are plain functions.** `div(class: "card", children: [p(children: [text("Hi")])])` is the form that works today. HTML-shaped tags (`<div class="card"><p>Hi</p></div>`) come later and lower to the same calls, so no API changes.
2. **Web names keep web meaning.** An element, attribute or CSS property with a web name behaves as the HTML and CSS standards say. What the framework can't match, it refuses when compiling. Nothing with a web name behaves differently.
3. **State is a handle.** `use_state(0)` gives a `State<Int>`. A lambda keeps a copy of the handle, and writing through it reaches the same state, because a Kavach lambda can't change an outside variable (Kavach spec 3.3).
4. **Hooks are Kavach hooks.** Every `use_` function is a `hook fn` (Kavach spec 3.11). The compiler gives each call place its own id and refuses hooks under `if`, in loops and in lambdas. A component that calls a hook is a hook, and React's `key` is Kavach's `key:` on a hook's call.
5. **The program owns the loop.** `while app.wait() { app.show(shop(key: "root")) }`, inside `provide App = app { … }` when a component uses a hook: a Kavach package can keep no state of its own, so hooks find the app there. A hook can't be a function value (Kavach spec 3.11), so the framework can't be handed `App` to call.
6. **Tests run the same program.** `roop.test_app(events: [...])` gives an `App` whose `wait` plays scripted events with no window. The same loop renders it, and dumps print what a person or a screen reader would get.

## Choices a maintainer settled

A maintainer kept every choice in the "Taken here" column on 2026-12-09. Each is still cheap to change: names live in [catalog/](https://github.com/Mithlesh04/Kavach-Roop/blob/main/catalog/README.md), and a rename rewrites every case mechanically.

| # | Choice | Taken here | Other options |
|---|---|---|---|
| 1 | Element names | HTML's (`div`, `p`, `button`, `input`), lowercase | Own names (`Box`, `Row`, `Text`) as React Native does |
| 2 | Block layout and margin collapsing | In, as on the web, so `p` and `h1` keep their web margins | Leave block flow out (the first report's subset) and refuse `display: block` |
| 3 | Hook names | React's, in snake case: `use_state`, `use_ref`, `use_memo`, `use_effect`, plus `use_task` | Own names |
| 4 | Snapshot reads | `state.get()` gives the value at the last render; `update` sees queued writes (React) | `get` sees every write at once |
| 5 | The root call | `app.show(App(key: "root"))`: a stateful root needs a key, as a hook called in a loop does | A compiler change that lets a package call a hook through a value |
| 6 | Unknown class | A warning on standard error, once per name | A panic; a compile error (needs class names known while compiling) |
| 7 | Text in tests | Measured with a test font with Ahem's metrics for all of Unicode, as the web's own tests use Ahem | The system font, with tolerances |
| 8 | Duplicate `id` among siblings | A panic that names it | A warning |
