# 5. Events and input

## 5.1 Handlers

A handler is a named argument holding a function. Every element takes these; form controls take more (catalog [events.toml](https://github.com/Mithlesh04/Kavach-Roop/blob/main/catalog/events.toml)):

| Handler | Type | Called when |
|---|---|---|
| `on_click` | `fn()` or `fn(roop.Click)` | The primary button is pressed and released on the element, or the keyboard activates it as on the web: Enter or Space on a focused button or checkbox, Enter (not Space) on a focused link |
| `on_double_click` | `fn()` or `fn(roop.Click)` | A second click within the system's double-click time and distance. As in the DOM, a double click calls `on_click` twice, then `on_double_click` once |
| `on_context_menu` | `fn(roop.Point)` | The secondary button is released, or the menu key is pressed; the point is in the element's own pixels |
| `on_pointer` | `fn(roop.Pointer)` | Every pointer event: down, up, move, enter, leave, with the button, position and modifiers |
| `on_wheel` | `fn(roop.Wheel)` | The wheel or touchpad scrolls over the element |
| `on_key` | `fn(roop.KeyPress)` | A key is pressed while the element or something inside it has focus |
| `on_before` | `fn(roop.Event)` | Any event that travels, on its way in, before every other handler (5.2) |
| `on_outside` | `fn()` | A press lands outside the element. A `stop()` elsewhere doesn't keep it away |
| `on_focus` | `fn(Bool)` | The element gains (`true`) or loses (`false`) focus. It does not bubble, as the DOM's `focus` event |

The values handlers get:

```kavach
type PointerKind = Down | Up | Move | Enter | Leave
type Pointer { kind: PointerKind, button: Int, x: Float, y: Float, ctrl: Bool, shift: Bool, alt: Bool, meta: Bool }
type Point { x: Float, y: Float }
type Wheel { dx: Float, dy: Float, ctrl: Bool, shift: Bool, alt: Bool, meta: Bool }
type Click { x: Float, y: Float, count: Int, ctrl: Bool, shift: Bool, alt: Bool, meta: Bool, from: From }
type From = Mouse | Touch | Keyboard | Reader
type Event = Click(click: Click) | Pointer(pointer: Pointer) | Wheel(wheel: Wheel) | Key(key: KeyPress) | Menu(at: Point)
```

- `button` is `0` for the primary button and `2` for the secondary one, as the DOM's `button`.
- `x` and `y` are CSS pixels from the element's own top-left corner, for `Pointer` and `Point` alike.
| `on_drop` | `fn([roop.Dropped])` | Files or text are dropped on it (6.5) |

- A handler is any function value: a lambda or a named function. A lambda keeps copies of what it uses (Kavach spec 3.3), so it changes state through a `State` handle (4.3), never through a variable.
- A handler that can fail is a compile error: handle the error inside it. A panic in a handler is caught by the framework and printed on standard error as `roop: panic in on_click of body > div > button#save: <the panic's message>`, with the handler's name and the element's path (8.5), and the program goes on; the state writes the handler queued before the panic are dropped.

## 5.2 The order events go in

An event's way is its target (the deepest element under the pointer, or the focused element for keys) and everything around it. It is worked out once, before the first handler runs. Then:

1. **In:** `on_before` of each element on the way, from the outside in. This is the DOM's capture phase.
2. **Out:** the event's own handler of each element, from the inside out. This is **bubbling**.
3. **The element's own action:** typing into a field, Tab moving focus, Enter or a click ticking a box, following a link or submitting a form, the wheel scrolling, a press moving focus.

Every event has two methods:

- `e.stop()`: no element further along gets the event. Its own action still happens.
- `e.prevent()`: the own action doesn't happen. The other handlers still run.

```kavach
div(on_click: () => open(order.id), children: [
    button(on_click: e => {
        e.stop()
        remove(order.id)
    }, children: [text("Delete")]),
])
```

Called after the event has ended, both do nothing, and a development build warns. `on_focus`, and `Enter` and `Leave` of `on_pointer`, don't travel: they belong to one element.

- `on_click` on a parent and on its child both run, the child's first, unless the child's calls `stop()`. A click on a `disabled` control reaches no handler, its own or its parents', as on the web.
- Handlers run one at a time, in order, on the task that calls `app.wait`. The writes they queue are applied together before the next render (4.3).

## 5.3 Form controls

HTML's `type` attribute is `kind` here, as `type` is a Kavach keyword (Kavach spec 1.6). Its value is a variant of `roop.InputKind`: `Text` (the default), `Search`, `Email`, `Password`, `Url`, `Tel`, `Number`, `Checkbox`, `Radio`, `Range`, `Hidden`. In the tag form, `<input type="checkbox">` becomes `input(kind: InputKind.Checkbox)`.

`value` is a `String` for every kind, as the web's `input.value` is. A range's value is `"50"`, and the program converts it with `Float(s)`; a range whose value is `""` (the default) sits at the midpoint, as HTML's does. `min`, `max` and `step` are `Float?`, default `none` (HTML's defaults).

| Element | Value attributes | Handler |
|---|---|---|
| `input()` with `kind` `Text`, `Search`, `Email`, `Password`, `Url` or `Tel` | `value: String`, `placeholder`, `max_length` | `on_input`, `on_change` |
| `input(kind: InputKind.Number)` | `value: String`, `min`, `max`, `step` | `on_input`, `on_change` |
| `input(kind: InputKind.Checkbox)` | `checked: Bool`, `indeterminate: Bool = false` (the state `mixed`) | `on_change` (with `checked`) |
| `input(kind: InputKind.Radio)` | `checked: Bool`, `name` | `on_change` (with `checked`) |
| `input(kind: InputKind.Range)` | `value: String`, `min`, `max`, `step` | `on_input`, `on_change` |
| `textarea` | `value: String`, `rows: Int = 2`, `placeholder`; no `children` | `on_input`, `on_change` |
| `select` with `option` children | `value: String` | `on_change`, when an option is picked |
| `option` | `value: String` (default: its text), `selected: Bool = false`, `disabled: Bool = false` | |
| `button` | `kind: roop.ButtonKind = ButtonKind.Submit`, `disabled` | `on_click` |

- `on_input: fn(String)` gets the new value on every change, for every kind, once per grapheme typed.
- `on_change: fn(roop.Change)` gets `type Change { value: String, checked: Bool }`, React's `e.target.value` and `e.target.checked`. A checkbox or radio calls it when `checked` changes; a text kind or `textarea` when focus leaves, or Enter is pressed, after a change; a `select` when an option is picked.
- Controls (`input`, `textarea`, `select`) take `required: Bool = false`, `readonly: Bool = false` and `invalid: Bool = false` (as `aria-invalid`). Each sets the state of that name (8.4).

```kavach
input(kind: InputKind.Range, id: "volume", label: "Volume", value: volume.get(), on_input: s => volume.set(s))
input(kind: InputKind.Checkbox, id: "sugar", label: "Sugar", checked: sugar.get(), on_change: c => sugar.set(c.checked))
```

**Forms.** `form(on_submit: fn())` calls `on_submit` on Enter in a single-line text field inside it, or a click on a `Submit` button inside it. Nothing reloads. `button`'s `kind` is `ButtonKind.Submit` (the default, as on the web) or `ButtonKind.Button`; a `Submit` button outside a form acts as `Button`. There is no `Reset`. `fieldset(disabled: Bool = false)` disables every control inside it.

```kavach
form(on_submit: () => save(name.get()), children: [
    input(id: "name", label: "Name", value: name.get(), on_input: s => name.set(s)),
    button(children: [text("Save")]),
])
```

**Disclosure and dialogs** are controlled, as values are:

- `details(open: Bool = false, on_toggle: fn(Bool))`: a click, Enter or Space on its `summary` calls `on_toggle(!open)`. It opens only when the program gives `open: true` back. Its `summary` has the state `expanded` from `open`.
- `dialog(open: Bool = false, modal: Bool = false, on_close: fn())` is a dialog inside the window, shown only while `open`. With `modal: true` it is shown as the web's `showModal()` shows it: in the top layer, with a `::backdrop`, the rest of the window inert; Escape calls `on_close`. Its role is `dialog`, its name its `label`.

```kavach
details(open: shown.get(), on_toggle: o => shown.set(o), children: [
    summary(children: [text("Shipping")]),
    p(children: [text("Free over 500")]),
])
```

**Other values:** `progress(value: Float? = none, max: Float = 1.0)` (`none` is an indeterminate bar); `meter(value: Float, min: Float = 0.0, max: Float = 1.0, low: Float? = none, high: Float? = none, optimum: Float? = none)`; `ol(start: Int = 1, reversed: Bool = false)`; `li(value: Int? = none)`.

**Controlled values.** A control shows the `value` (or `checked`) it was given at the last render. Typing calls `on_input` with the new text; if the program doesn't give that text back as `value` in the next render, the control shows the old text again, as in React. The caret and selection stay where the person left them whenever the text they typed is given back.

## 5.4 Focus and the keyboard

- Focus moves as on the web: Tab goes to the next element in the Tab order (controls, links with `href`, and elements with `tab_index: 0`, in tree order; then positive `tab_index` values first, in their order), Shift+Tab goes back. Tab after the last element wraps to the first, and Shift+Tab before the first wraps to the last.
- A click on a focusable element focuses it, one with `tab_index: -1` too, as on the web: `-1` only keeps it out of the Tab order. A click elsewhere leaves focus where it was, unless it lands on another focusable element.
- A focused control that becomes `disabled` loses focus, and then nothing is focused.
- Each window has its own focus, and Tab stays within its window. `app.focused()` (9.3) looks in the window last focused: the main one, unless a `window` element was clicked or opened since.
- `:focus-visible` matches when focus came from the keyboard, as browsers decide it.
- `roop.focus(id: String) -> Bool` moves focus by code, from a handler or an effect. An `id` no element has, or an element that can't take focus, does nothing and gives `false`.
- Keys are named as in the DOM's `KeyboardEvent.key` (`"a"`, `"Enter"`, `"ArrowLeft"`) and `code` (`"KeyA"`): `KeyPress(key: String, code: String, ctrl: Bool, shift: Bool, alt: Bool, meta: Bool, repeat: Bool)`. The list is [catalog/keys.toml](https://github.com/Mithlesh04/Kavach-Roop/blob/main/catalog/keys.toml).

## 5.5 Text editing

Text fields edit as the platform's own fields do: caret movement by character, word and line; selection with Shift and the pointer; double-click selects a word; cut, copy, paste and undo with the system's shortcuts (Ctrl on Windows and Linux, Cmd on macOS). Selections and caret steps never split a grapheme cluster.

- Backspace and Delete remove one whole grapheme cluster.
- `max_length` counts UTF-16 code units, as HTML does: an emoji outside the Basic Multilingual Plane counts 2.

## 5.6 Composed text (IME)

While an input method composes text, the field shows the composition, underlined, at the caret, and `on_input` isn't called. When the composition is committed, `on_input` is called once with the whole new text. When it is cancelled, the field shows what it had before. The caret's rectangle is told to the system so the candidate window opens beside it (Kavach's `win.set_caret`).

## 5.7 Scrolling by code

`roop.scroll_into_view(id: String) -> Bool`, from a handler or an effect, scrolls the nearest scrollers (the window too) so the element is in view, as the web's `scrollIntoView()` with its defaults does. An `id` no element has does nothing and gives `false`.

```kavach
fn go_to_total() {
    if !roop.scroll_into_view("total") {
        print("no total yet")
    }
}

button(on_click: go_to_total, children: [text("Go to total")])
```

## 5.8 Details settled after the first corpus (2026-12-09)

- `on_toggle`, `on_close` and `on_submit` are optional, default `none`, as every handler is.
- **The menu key** gives `on_context_menu` the centre of the focused element's box, in its own pixels.
- **Pasting past `max_length`** keeps the longest start of the pasted text that fits and ends on a whole grapheme cluster.
- **`:focus-visible`** matches after focus by Tab, `roop.focus` or `Do.Focus`, unless the last input was the pointer, as browsers decide it.
- **A non-modal `dialog(open: true)`** is shown as setting HTML's `open` attribute shows it: focus doesn't move.
- **A `select`** adds nothing to `app.text()`; its accessibility line is `combobox "<name>" value="<shown option>"`.
- **Editing keys are the platform's** (5.5), so the web oracle doesn't check them: Backspace removes a whole grapheme cluster (5.5), where some browsers remove one code point of an Indic cluster.
- **Screen-reader actions** (`Do.Reader`): `Click` moves focus as a click does; `SetValue` doesn't move focus, calls `on_input` once with the whole value, then `on_change`.
