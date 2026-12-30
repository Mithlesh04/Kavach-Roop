# 9. Testing

A test runs the program's own render loop against a **test app**: no window, no GPU, no capability, a frozen clock, the test font (3.4), and events from a script. Everything it shows is a text dump, so a test's expected result is plain text, and the same dumps are what AI models learn from.

## 9.1 The test app

```kavach
fn test_app(title: String = "Test", width: Int = 400, height: Int = 300, events: [Do] = [], styles: [Sheet] = [], fonts: [Font] = [],
            prefs: Prefs = Prefs(), scale: Float = 1.0, finish_tasks: Bool = true, on_link: (fn(String))? = none,
            store_limit: Int = 256_000_000) -> App
```

It is `roop.test_app`. It gives an `App`, the same type `roop.open` gives, so the loop is the program's own:

```kavach
use roop.{test_app, Do}

fn main() {
    const app = test_app(events: [Do.Click(target: "#plus"), Do.Click(target: "#plus")])
    provide App = app {
        while app.wait() {
            app.show(counter(key: "root"))
        }
    }
    print(app.text())                   // Count: 2, a blank line, then +1 (innerText puts a blank line around a `p`)
}
```

**What `wait` does in a test app.** The first call gives `true`. Each later call:

1. runs the effects of the last render (4.5), and finishes every task `use_task` started, in the order they started (each task's capabilities are the fakes Kavach's tests give, Kavach spec 11.5);
2. applies the queued writes; if a render is needed, gives `true`;
3. otherwise takes the next scripted event, plays it (calling handlers, which may queue writes), and goes back to step 1;
4. when no event is left and nothing is pending, gives `false`.

`store_limit` is how many bytes the pictures' store may take before far pictures are let go (7.1), as in a window; a test makes it small to see that happen.

With `finish_tasks: false`, step 1 finishes no task: tasks end only on `Do.FinishTasks`, in the order they started, so a script can change a task's inputs while it runs.

The clock moves only on `Do.Wait`. A transition or animation still running when the events run out doesn't keep `wait` going: the loop ends with the values of that moment, so a case samples a transition by putting `Wait` events in its script and a dump after each render. A `use_interval` (4.5) runs only inside a `Wait`: `Wait(1000)` with a 300 ms interval runs it 3 times, in order, each like a handler.

A test app has its own clipboard, empty at the start: copy and cut fill it, and paste reads it. It never touches the system's clipboard.

So the renders are: the first one, one for each event that needs one, one for each task that ends, and one for each round of effects that writes state. A task's `Loading` render always comes before its `Done` render. An event that changes what a selector matches (`:hover` after `Hover`, `:focus` after `Tab`, `:active` while a button is down), moves focus, or scrolls something needs a render, as the picture changes. An event that changes nothing (a `Resize` to the size the window has) needs none.

## 9.2 Scripted events: `Do`

A target is a selector, in the syntax style sheets take (2.3): `"#plus"`, `"button"`, `".row:nth-child(2) input"`. It names the first element that matches, in tree order. A target nothing matches is a panic: `no element matches "#plu"`. A pointer event lands on the centre of the target's border box.

**The pointer's path.** In one pointer `Do`, the pointer moves from where it was (at the start: outside the window) to the target's centre, giving enter events on the elements it goes into and leave events on those it leaves, then presses and releases. Two `Click`s never make a double click; only `DoubleClick` does.

| Event | Does what a person does |
|---|---|
| `Click(target)`, `DoubleClick(target)`, `RightClick(target)` | Presses and releases the button there |
| `PointerDown(target)`, `PointerUp(target)`, `Hover(target)`, `Unhover` | One step of a pointer |
| `Type(target, text)` | Types each grapheme of `text` as a key press, at the caret of a focused field; an unfocused field is focused first, with the caret at the end. It is one event: no render between graphemes, and `on_input` once per grapheme |
| `Select(target, value)` | Picks the option of a `select` whose value is `value`, the same on every system |
| `Key(key, ctrl: false, shift: false, alt: false, meta: false)` | Presses and releases one key, named as in 5.4, on the focused element |
| `Shortcut(keys)` | `"Ctrl+S"`: the keys together, `Ctrl` read as Cmd on macOS |
| `Tab`, `ShiftTab` | Moves focus as the Tab key does |
| `Focus(target)`, `Blur` | Moves focus there, or nowhere |
| `Compose(target, text)`, `Commit`, `CancelCompose` | An input method's composition (5.6) |
| `Scroll(target, dx: Float, dy: Float)` | Scrolls the target by CSS pixels, as a wheel would. `Scroll("body", 0.0, 100.0)` scrolls the window (3.1) |
| `Resize(width, height)`, `Scale(factor)` | The window's size, or the screen's scale, changes |
| `Wait(ms)` | Moves the frozen clock on: transitions, animations, timers, tooltips |
| `Prefs(prefs)` | The system's settings change (6.6) |
| `Paste(target, text)` | Puts `text` on the test app's clipboard, then pastes it, at the caret as `Type` does |
| `Reader(target, action)` | A screen reader's action on the target (8.4): `ReaderAction.Click`, `Focus`, `SetValue(value)`, `ScrollIntoView`, `Increment`, `Decrement` |
| `DragOver(target, items)`, `Drop(target, items)` | Holds files or text over an element, then drops them (6.5). `Drop` alone drags over and drops in one step |
| `DragOut(target)` | Drags a `drag_source` out of the window (6.5) |
| `Menu(path)` | Picks a menu item: `"File/Open"` from the menu bar, `"Copy"` from an open context menu, `"tray/Quit"` from the tray's menu. A path that names no item is a panic: `no menu item "File/Opn"` |
| `Tray` | Clicks the tray icon |
| `FinishTasks` | Ends every running task (with `finish_tasks: false`) |
| `CloseWindow(title)` | Presses a window's close button |

A pointer event whose target's centre is outside the window is a panic: `"#row-3000" is outside the window`. Scroll it into view first.

```kavach
const app = test_app(events: [Do.Type(target: "#qty", text: "2"), Do.Select(target: "#size", value: "m"), Do.Reader(target: "#volume", action: ReaderAction.Increment)])
```

## 9.3 Dumps

Each dump is a `String`. Numbers in dumps are CSS pixels, written with no more than 2 decimals: rounded half to even, trailing zeros and a trailing `.` removed, and `-0` written `0`. So `16`, `12.5`, `33.33`.

**`app.layout() -> String`**: one line per box, in tree order, indented two spaces per level, starting with `body`. An element is its tag, then `#id` if it has one, then `.class` for each class, then its border box: `x,y widthxheight`, from the window's top-left. Each line box of text is a line: the text in double quotes, then its box. An element with `display: none` and its children are left out; one with `display: contents` is left out but its children are shown at its level. An element with `visibility: hidden` is shown, as it takes its space, but `app.text()` and `app.a11y()` leave it out. Desktop elements (6.3) have no box and are left out. A `window` element's content is dumped by `app.layout(window: "Settings")`.

Fragments follow the DOM's `Range.getClientRects()`:

- Each fragment of an inline box, and each fragment of text, is a line with its own box: a `span` split over two lines is two lines.
- A justified line's box is its laid-out width. A line cut with an ellipsis shows the `…` in its text. Spaces that hang at the end of a line are not counted.
- A line box holding only a `br` is the line `"" x,y 0x16`.
- Text under `text-transform` is shown transformed, here and in `app.text()`.

With the sheet `p { margin: 0 }`, a `div` holding two paragraphs dumps as:

```
body 0,0 400x300
  div 0,0 400x32
    p#shown 0,0 400x16
      "Count: 0" 0,0 128x16
    p#note 0,16 400x16
      "Click +1" 0,16 128x16
```

Without that sheet, each `p` keeps its default margins of 1 em (16 px), and they collapse as CSS says. Every element's default style comes from the HTML standard (2.4), so a hand-worked layout must count it.

Positions are after scrolling: a box scrolled out of view keeps its line, with the place it has now, outside its scroller's box.

**`app.text() -> String`**: the text a person sees, as the DOM's `innerText` of `body` gives it, so the web oracle checks it too: block boundaries and `br` make line breaks, the text of an inline-block (a `button` in a `p`) sits in its line, and text hidden by `display: none` or `visibility: hidden` is left out. Text is in the order it is written (logical order), not the order bidirectional text shows it in. A text field's value is not in it, as `innerText` leaves it out, so an empty field adds nothing.

**`app.tree() -> String`**: the node given to `show` (not `body`), one line per node, indented as `layout`: the tag, `#id`, `.class`es, then each attribute that isn't its default as `name=value`, in the order the catalog lists the element's attributes (the global ones of 1.3 first, in their order). Values are written as Kavach's `print` writes them, except: a text in double quotes, with `"` and `\` written `\"` and `\\`; a `Bool` as the bare name when `true`; a union value as its variant's name (`kind=Checkbox`, `role=Alert`); a `Style` as `style`; a function as the attribute's name alone (`on_click`). Text nodes are their text in double quotes.

**`app.a11y() -> String`**: the accessibility tree (8), one line per node, indented as `layout`. It follows WAI-ARIA 1.2, HTML-AAM and AccName exactly. Each line is:

1. the role, by its WAI-ARIA name (`img`, not `image`);
2. the name in double quotes, when it has one;
3. the states that are set, separated by spaces, in this order: `focused`, `disabled`, `checked`, `mixed`, `expanded`, `selected`, `required`, `invalid`, `readonly`, `protected`;
4. `value="…"`, only when the value is not empty (a password's value is never shown);
5. `level=N` for a heading.

Generic elements are left out, their children shown at their level (8.1). Text children are lines `text "…"`, except under roles whose children are presentational (`button`, `checkbox`, `img`, `option`, `progressbar`, `slider`, …), where the text only names its parent.

```
window "Counter"
  paragraph
    text "Count: 0"
  button "+1" focused
```

**`app.style(target, property) -> String`**: the property's value for the target (which may end in `::placeholder`) as a browser's `getComputedStyle` gives it: `"rgb(37, 99, 235)"`, `"16px"`, `"flex"`. Because a browser gives the same text, these are checked against the web oracle.

**`app.box(target) -> roop.Rect`**: the target's border box, `Rect(x: Float, y: Float, width: Float, height: Float)`.

**Other facts**

| Call | Gives |
|---|---|
| `app.focused() -> String` | The focused element's path (8.5) in the window last focused (5.4), or `""` |
| `app.renders() -> Int` | How many times `show` ran |
| `app.windows() -> [String]` | The titles of the open windows, the main one first |
| `app.warnings() -> [String]` | The warnings so far, as printed on standard error |
| `app.links() -> [String]` | The links clicked, in order, when no `on_link` was given to `test_app` |
| `app.dragged_out() -> [Dropped]` | What `DragOut` dragged out of the window |
| `app.frame_of(target) -> Int` | The frame an animated `img` shows (7.1) |
| `app.decoded() -> Int` | How many pictures the store has decoded: a picture is decoded once, however often a component makes it (7.1) |
| `app.pixels() -> image.Image` | The window drawn by the CPU renderer over white, in device pixels (the window's size times its scale), colours mixed as light (2.7) |
| `app.gpu_pixels() -> image.Image ! UiError uses Window` | The same picture drawn by the GPU renderer, into a picture off the screen: no part of a colour more than 2 of 255 from `app.pixels()`. `UiError.NoDisplay` where there is no GPU, not even the system's software one |

Every dump gives the state after the latest `wait`: the last render, with the effects of the events played since.

## 9.4 Determinism

A test app gives the same dumps on every system and in both engines: the font is the test font (3.4), the clock is frozen, the clipboard is the app's own, the scale is `1.0` unless the script changes it, tasks run in a fixed order, and system settings are `Prefs()` (light, no high contrast, motion allowed, text scale 1.0) unless given.

## 9.5 Details settled after the first corpus (2026-12-09)

- **`Do.Unhover`** moves the pointer outside the window. **`Do.Scroll`** gives one wheel event with the `dx` and `dy` it was given.
- **`app.focused()`** reads the main window until another window is clicked or focused, even when a `window` element is open from the first render.
- **A click with no handler** renders only when it changes what a sheet's selectors match, or moves focus.
- **`app.text()`** follows `innerText` in every detail, a trailing `br` too (it gives a trailing line break).
- **`app.layout()`** writes an inline box split over lines as its fragments' lines first, then its children's lines. **`app.tree()`** gives `fragment` and `nothing` no line of their own; their children are at their level.
- **A tray icon** whose bytes don't decode gives the warning an `img` does (7.1).
- **Warnings are checked.** A case whose run prints a warning says so with `expect stderr`, as an unmarked compile warning fails a case.
- **Catalog axes.** `from = "elements-*"` reads the `[[element]]` entries only; `[[input_type]]` entries are read with `each = "input_type"`. A row's value is put in once: a `{name}` inside a value is not replaced.
