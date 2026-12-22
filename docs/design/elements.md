# Holding an element: refs, added events and direct changes

**Status: approved by a maintainer (2026-12-22), with every answer proposed at its end. Not built yet.** How a program reaches one element and does what people do in JavaScript with `document.querySelector`, `addEventListener`, `el.classList` and `el.style`.

## The idea

In a browser, JavaScript and React both change the same element, and neither knows of the other. A class added by hand vanishes at some later render, or stays for ever. That is a fault of the web, and Roop doesn't copy it. Here each thing has one owner:

| What | Owner | Changed by |
|---|---|---|
| Which elements there are, their text, children and values | The component | State |
| Looks and listeners added from outside | The **element handle** | `change`, `listen`, `replace`: laid over what the component gives, until undone |
| Focus, scrolling, selection, playing | The person and the program | Actions |

## 1. Getting a handle

```kavach
fn search() -> roop.Node {
    const field = use_element()
    <div>
        <input ref={field} label="Search" />
        <button on_click={() => field.focus()}>Find</button>
    </div>
}
```

| Way | For |
|---|---|
| `use_element()` and `ref={field}` | An element of this component, as React's `useRef` |
| `roop.element("#total") -> Element?` | The first that matches a selector, as `querySelector` |
| `roop.elements(".row") -> [Element]` | All of them, in order, as `querySelectorAll` |
| A parameter, `field: roop.Element` | An element inside a child component: the parent makes the handle, the child puts it in `ref` |

- **A handle names an element; it isn't one.** It can be kept, passed on and compared. When the element leaves, reads give `none` and actions do nothing and give `false`. Nothing panics, and nothing is kept alive by it.
- One handle in two elements at once is a panic that names both. In a list, each row's component makes its own.
- Handles are used in handlers, effects and tasks. In a component's own body they are refused, as for a state write: the element may not be there yet, and its place would be the last render's.

## 2. Reading

| Call | Gives | JavaScript |
|---|---|---|
| `el.exists()` | `Bool` | `isConnected` |
| `el.box()` | `Rect?`, its place in the window | `getBoundingClientRect()` |
| `el.style("width")` | `String?`, the computed value | `getComputedStyle(el).width` |
| `el.text()`, `el.value()` | `String?` | `innerText`, `value` |
| `el.is_focused()`, `el.is_hovered()` | `Bool` | `matches(":focus")` |
| `el.scroll()` | How far it is scrolled | `scrollTop`, `scrollLeft` |
| `el.parent()`, `el.children()` | Handles | `parentElement`, `children` |

They tell what the last layout gave. After a state write in the same handler, the new places aren't there yet. An effect runs after layout and **before** the picture is drawn, so measuring and correcting there never flickers. (React needs a second kind of effect for that.)

## 3. Acting

`focus()`, `blur()`, `click()`, `scroll_to(x, y)`, `scroll_into_view()`, `select(from, to)`, `hold_pointer()`, and for players `seek(seconds)`.

- `click()` goes the whole way of [events.md](events.md), so `disabled` and `stop` count.
- Each gives whether it could.
- `roop.focus("name")` and the other calls by id stay, as the short form.

## 4. Adding and replacing events

The arguments are the same as an element's own handlers, so they are checked in the same way:

```kavach
use_effect((), _ => {
    card.listen(on_click: e => log_click(e), on_hover: over => warm_up(over))
})

const stop = card.replace(on_click: e => {
    if confirmed() { e.original() }
})
stop.end()                       // the card's own on_click is back
```

| Call | Does | JavaScript |
|---|---|---|
| `el.listen(on_click: …)` | Adds a listener. The element's own handler runs first, then added ones, oldest first | `addEventListener` |
| `el.replace(on_click: …)` | Runs instead of the element's own. `e.original()` calls that one | `el.onclick = …` |
| `l.end()` | Takes it away again | `removeEventListener` |

- Both give a `Listener`. Ending one twice does nothing.
- **They end by themselves** when the element leaves. One made in an effect also ends before that effect runs again, and when its component leaves. In JavaScript, forgetting this is the usual cause of handlers that run two, three, ten times.
- Two `replace` calls for one event stack: the newest runs, and its `e.original()` calls the one before.
- `e.stop()` keeps the event from elements further out. Listeners on the same element still run; `e.stop_all()` ends those too.
- They belong to the element, not to its place: when a list is sorted, a row keeps its listeners, as it keeps its state.

## 5. Changing looks directly

```kavach
const marked = card.change(add_class: "found", style: css"outline: 2px solid orange")
marked.end()
```

`change` takes `add_class`, `remove_class`, `style`, `hidden`, `title`, `label` and `disabled`. It is laid over what the component gives:

1. The component's own attributes are the base, from every render.
2. Changes lie on top, oldest first.
3. `end()` takes away that one change. The base shows again, as it is now, not as it was then.

So a render never loses a change, and a change never damages what the component wants. It ends by itself as a listener does.

**For short motion,** `el.animate(css"opacity: 0", css"opacity: 1", ms: 200)` plays once over the element's style and ends. It doesn't call the program.

## 6. What stays with state, and why

| In JavaScript | In Roop |
|---|---|
| `appendChild`, `removeChild`, `innerHTML` | A list in state, shown with `for` |
| `el.textContent = …` | `{name.get()}` |
| `input.value = …` | `value` from state |
| `document.createElement` | A component |
| `setAttribute("data-x", …)` | A parameter, a state or a ref |

Two owners of the same children is how React pages break when other code changes the DOM. `innerHTML` is also how text from outside becomes code. So neither is offered. A program that needs to draw freely has `canvas`.

## 7. Loopholes and what closes them

| Loophole | Closed by | Test |
|---|---|---|
| A handle kept after its element left | It finds the element by name each time | Use one after each way to leave |
| A new element at the same place takes the old one's listeners | The handle remembers which arrival it is of | Remove and add within two renders |
| Listeners pile up in an effect that runs often | They end with that run | An effect that runs 100 times, one click |
| A listener added during its own event | It hears the next event, not this one | `listen` inside the handler |
| A listener ended during its event | It doesn't run any more in this one | The first ends the second |
| `replace` calls `e.original()` twice, or later | The second call does nothing, as does a late one | Both |
| `change` hides the element that has focus | Focus goes nowhere, as for any hidden element | `hidden: true` while typing |
| `change` in `on_resize`, which changes the size | The round limit, 100 | A box that grows |
| A handle used from another window | It knows its window | Two windows with the same ids |
| A `change` of `disabled` during a press | The press ends with `Cancel` | Disable from `on_pointer` |

## Settled by a maintainer (2026-12-22)

| # | Question | Answer |
|---|---|---|
| 1 | `listen`, `replace` and `change` take the same names as attributes | Yes: checked while compiling, and nothing new to learn |
| 2 | Changes are a layer over the component's attributes | Yes |
| 3 | No direct change of children, text or values | Yes |
