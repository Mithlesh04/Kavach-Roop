# Events and how they travel

**Status: approved by a maintainer (2026-12-19), with every answer proposed at its end. Built so far: `stop`, `prevent`, `Click`, `on_before`, `on_outside`, and keys without `Handled`.** How an event finds its element, in which order handlers run, how one is stopped, and every kind of event. It extends [API 5](../api/05-events-and-input.md); what it changes there is listed at the end.

**The gap today:** `on_click` is `fn()`, so a handler can't stop a click from reaching its parent. A card that opens on a click can't hold a Delete button.

## 1. Writing a handler

A handler takes nothing, or the event:

```kavach
<button on_click={() => save()}>Save</button>

<div class="card" on_click={() => open(order.id)}>
    <button on_click={e => { e.stop(); remove(order.id) }}>Delete</button>
</div>
```

Both forms fit one attribute, whose type is `(fn() | fn(Click))?`. I tested this in Kavach 1.0.2. So every handler written today stays as it is.

| Method | Does | In the DOM |
|---|---|---|
| `e.stop()` | No element further out gets this event | `stopPropagation` |
| `e.prevent()` | The element's own action doesn't happen | `preventDefault` |

They are two things, and both are needed. A checkbox inside a clickable row calls `stop`, and must still tick. A link that opens a dialog calls `prevent`, and the row may still count the click.

Both work only while the event is being handled. Called later, from a task that kept `e`, they do nothing, and a development build warns.

## 2. The way an event goes

```
window → body → div → button      1. on_before, from the outside in
window ← body ← div ← button      2. the handler, from the inside out
                                  3. the element's own action, unless prevented
                                  4. the writes are applied, then one render
```

1. **The target** is the topmost element at that place in the picture on the screen. For keys and text it is the focused element, or the body.
2. **The path** is the target and everything around it, taken once. Handlers can't change it: no render happens until the event has ended.
3. **Handlers are those of the latest render,** as is whether the element is disabled. If a render since the picture removed the element, the event is dropped. So a fast second click on Save, after the first one disabled it, does nothing.
4. **`on_before: fn(Event)`** runs first, from the outside in, for every kind of event. It is the DOM's capture phase in one attribute, instead of one more for each kind. Stopped there, the event never reaches the elements inside.
5. **A panic** in one handler is reported, and its writes are dropped. The event goes on to the next element.
6. Events that come while a handler runs wait their turn.

**Kinds that don't travel:** enter and leave, focus, resize, visible, scroll, load, error and the media events. They belong to one element. A parent that wants to know about focus inside it uses `on_focus_within`.

## 3. Every kind

| Group | Handlers | Own action that `prevent` stops |
|---|---|---|
| **Click** | `on_click`, `on_double_click`, `on_context_menu` | Submitting, ticking, following a link, opening `details`, the menu |
| **Pointer** | `on_pointer` (down, move, up, cancel), `on_hover(Bool)` | On down: moving focus, selecting text, scrolling by touch |
| **Gestures** | `on_pinch`, `on_rotate`, `on_long_press` | Zooming a scroller |
| **Wheel** | `on_wheel` | Scrolling |
| **Keys** | `on_key`, `on_key_up` | Typing, Tab, Enter, arrows, a menu's shortcut |
| **Text** | `on_before_input`, `on_input`, `on_change`, `on_compose` | On before: the edit |
| **Clipboard** | `on_copy`, `on_cut`, `on_paste` | Copying or pasting |
| **Forms** | `on_submit`, `on_invalid` | Focusing the first wrong field |
| **Focus** | `on_focus(Bool)`, `on_focus_within(Bool)` | — |
| **Outside** | `on_outside` | — |
| **Dragging** | `on_drag`, `on_drag_over`, `on_drop` | — |
| **Layout** | `on_resize`, `on_visible(Bool)`, `on_scroll` | — |
| **Media** | `on_load`, `on_error`, `on_time`, `on_end` | — |
| **Motion** | `on_motion_end` (a transition or an animation) | — |
| **Elements** | `on_toggle`, `on_close` | — |
| **Window** | the hook `use_window_event(run: fn(WindowEvent))`: close asked, focus, minimised, scale, settings, keys nothing else took | Closing the window |

A component's own events need nothing new: they are function parameters, such as `on_remove: fn(Int)`.

**A `Click` holds** `x`, `y`, `count`, `ctrl`, `shift`, `alt`, `meta` and `from`: `Mouse`, `Touch`, `Keyboard` or `Reader` (a screen reader). All four go the same way, so what works with a mouse works for everyone.

## 4. Pointers: mouse, finger and pen

- **One model.** `on_pointer` gets all of them, with an `id` for each finger. No second, pretended mouse event follows a touch.
- **A press holds its pointer.** Until it ends, moves go to the element that was pressed, wherever the pointer is. A slider keeps working when the hand slips off it.
- **Every press ends, with `Up` or `Cancel`.** `Cancel` comes when the system takes the touch, the touch became a scroll, the window lost focus, or the element left. So a drag can't get stuck.
- **A click** is a press and a release on the same element, or on the nearest one around both. A finger that moved more than 10 px was scrolling, and gives no click.
- **Hover is for pointers that can hover.** A tap doesn't leave `:hover` behind.
- `on_hover(true)` and `(false)` count an element together with what is inside it, so moving over a child gives nothing.
- **`on_outside`** runs when a press or the focus goes somewhere outside the element: for closing a menu. A `stop()` elsewhere can't hide it.

## 5. Keys and text

- The order is `on_before`, `on_key`, a menu's shortcut, then the key's own action.
- **While an input method composes, keys belong to it.** `on_key` isn't called, and Enter picks the word; it doesn't submit the form.
- Holding Enter clicks a button once. Repeats reach `on_key` with `repeat: true`.
- When the window loses focus, every key held down gets its `on_key_up`.
- `on_before_input` sees the edit before it is made, as `prevent` can refuse it: for a field that takes digits only. It also sees pasted, dropped and composed text.
- A program's `value` still decides what a field shows (API 5.3).

## 6. Where Roop is better than browsers on purpose

The rule (a maintainer, 2026-12-19): **where browsers do something badly, Roop does it right** and says so here. The web's names and habits stay; its faults don't.

| In browsers | In Roop |
|---|---|
| Half-transparent colours mix by their numbers, so edges and fades are too dark | They mix as light ([rendering.md](rendering.md#4-pixels)) |
| Gradients mix the numbers too, so the middle of blue to red is a dull purple | Through OKLab, so each step looks equally large |
| `stopPropagation` on a button keeps an open menu from noticing a click outside it | `on_outside` always notices |
| Dragging over a child gives leave and enter again and again, so the target flickers | An element counts with its inside |
| A disabled button gives no hover, so no tooltip can say why it is disabled | Hover works; clicks, keys and changes don't |
| A tap leaves `:hover` on | It doesn't |
| Holding Enter submits again and again | Once |
| Enter that ends a Japanese word may also submit, depending on the browser | Never |
| Wheel steps are lines, pages or pixels, for the program to sort out | Always pixels |
| A touch is followed by pretended mouse events | One event |

Layout, margins, the cascade and names stay the web's, since there the two agree on what is right.

## 7. Loopholes and what closes them

| Loophole | Closed by | Test |
|---|---|---|
| A second click runs the old handler | Handlers come from the latest render | Two clicks on a Save that disables itself |
| A handler removes the parent while the event travels | The path is taken once, and nothing renders meanwhile | The inner handler deletes the row |
| `stop()` called later from a task | It does nothing | A kept `e` |
| A modal opens during a press | The press gets `Cancel` | Open from `on_pointer` down |
| The focused element leaves during its own key | The key's own action is skipped | Escape removes the field |
| Focus moved from `on_focus` again and again | The round limit of effects, 100, counts these too | Two fields that send focus to each other |
| `on_resize` that changes the size it reports | The same limit | A box that grows by 1 px |
| A press on a control inside a `label` clicks twice | The label acts only for a press outside its control | Click the checkbox, then the text |
| A drop on a window with no place given | See below | — |

**Asked of Kavach, and this one blocks:** `FileHovered` and `FileDropped` say which file, but not where. So Roop can't tell which element a file was dropped on. Kavach 1.1.0 adds x and y to both events, in window pixels as `MouseMoved` gives them; Roop divides by the scale, as it does for the mouse. Windows and X11 give them; Wayland gives no drops at all (2026-12-23).

**Not known yet,** so nothing here may rely on it; Kavach will test both on Windows and Linux:

| Question | If yes | If no |
|---|---|---|
| Does `MouseMoved` go on outside the window while a button is held? | A slider follows the hand there | It stays at its last place, and goes on when the pointer comes back. If the button was let go outside, the press ends with `Cancel` |
| Does `Key` come while an input method composes? | Roop drops it while there is composed text, the Enter that ends it too | Nothing to do |

## 8. What changes in the API

| Today | Then |
|---|---|
| `on_click: fn()` | `fn()` or `fn(Click)`; the same for every handler that got nothing |
| `on_key` gives `Handled.Yes` or `Handled.No` | It gives nothing. `Handled.Yes` becomes `e.stop()` and `e.prevent()`. `Handled` goes |
| "There is no capture phase" (5.2) | `on_before` |
| `PointerKind.Enter` and `Leave` in `on_pointer` | `on_hover`; `PointerKind.Cancel` is new |

The change of `on_key` touches 26 files of cases, which a script can rewrite. The new handlers are additions with defaults, so nothing else has to change.

## Settled by a maintainer (2026-12-19)

| # | Question | Answer |
|---|---|---|
| 1 | `e.stop()` and `e.prevent()` instead of `Handled` | Yes: as in React, and one way for every event |
| 2 | `on_before` for capture | Yes, one attribute for all kinds |
| 3 | Which groups come first | Click, pointer, keys, text, focus, outside, wheel, clipboard. Then layout, dragging, gestures |
