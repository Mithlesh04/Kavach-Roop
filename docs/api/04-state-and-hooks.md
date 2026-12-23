# 4. State and hooks

## 4.1 The render loop

```kavach
use roop.{div, button, p, text, use_state}

fn counter() -> roop.Node {
    const count = use_state(0)
    div(children: [
        p(id: "shown", children: [text(`Count: {count.get()}`)]),
        button(id: "plus", on_click: () => count.update(n => n + 1), children: [text("+1")]),
    ])
}

fn main() ! Error uses Window {
    const app = try roop.open(title: "Counter", width: 400, height: 300)
    provide App = app {
        while app.wait() {
            app.show(counter(key: "root"))
        }
    }
}
```

- `app.wait() -> Bool` gives `true` once at the start, then each time the window needs a new render. It gives `false` when the window has closed. While it waits, it takes input, calls handlers, runs effects (4.5) and finishes tasks (4.5).
- `app.show(node)` lays the node out, draws it and shows it. A second `show` before the next `wait` is a panic: `show was called twice for one render`; a `show` before the first `wait` is a panic: `show was called before wait`. A pass of the loop with no `show` keeps the last picture and drops no state.
- A panic while rendering (in a component's body or a `use_memo` compute) is not caught: it ends the program, as any panic does (Kavach spec 5.6).
- A new render is needed when a state's value changed (4.3), the window's size or scale changed, the system's settings changed (6.6), a `use_task` finished, an animation or transition is running, or a style sheet changed.
- **`provide App = app { … }`** around the loop is how hooks, `roop.focus` and the other calls find the app. A hook with no app around it is a panic that shows this line. A program with no hook needs none.
- **The root call.** `counter` calls a hook, so it is a hook (Kavach spec 3.11), and a hook called in a loop needs a key. `counter(key: "root")` gives it the same id on every pass, so its state lasts. A root that calls no hook takes no key: `key:` on a call of a plain function is a compile error.

## 4.2 Hooks

Every `use_` function is a `hook fn`. Kavach's rules of hooks apply as written (Kavach spec 3.11): no hook under `if`, `match`, a loop, a lambda, `spawn`, after an early `return`, `try` or `fail`, or on the right of `and`, `or` or `??`, unless its call has a key where the spec allows one. Each refused place is a compile error with Kavach's code.

The state a hook keeps belongs to the call's id. Ids come from where the call is written and, through hooks that call hooks, from where each component is called, so two `counter()` calls in one list have two counts.

| Hook | Signature | Gives |
|---|---|---|
| `use_state` | `use_state<T>(first: T) -> State<T>` | A value that renders again when it changes |
| `use_ref` | `use_ref<T>(first: T) -> Ref<T>` | A value that lasts across renders and never causes one |
| `use_memo` | `use_memo<I, T>(inputs: I, compute: fn(I) -> T) -> T` | `compute(inputs)`, worked out again only when `inputs` changed |
| `use_effect` | `use_effect<I>(inputs: I, run: fn(I), cleanup: (fn(I))? = none)` | Runs `run` after a render when `inputs` changed |
| `use_task` | `use_task<I, T, E>(inputs: I, work: fn(I) -> T ! E) -> Load<T, E>` | Work in a task, and its result when it ends |
| `use_interval` | `use_interval(ms: Int, run: fn())` | Calls `run` every `ms` milliseconds while its component is in the tree (4.5) |

`I` and `T` of `use_state`, `use_memo`, `use_effect` and `use_task` must support `==` (a function, or a record holding one, is a compile error, as `==` on functions is: Kavach spec 2.16).

## 4.3 `use_state`

`State<T>` is a handle. Copies of it, kept by lambdas, all reach the same state.

| Method | Does |
|---|---|
| `get() -> T` | The value at this render. Writes made since don't change it until the next render. |
| `set(value: T)` | Queues the value |
| `update(change: fn(T) -> T)` | Queues a change. Each change gets the value the writes queued before it give. |

- **Writes are queued** and applied together before the next render, in the order made. So three `count.set(count.get() + 1)` in one handler add 1, and three `count.update(n => n + 1)` add 3, as in React.
- **No change, no render.** When the queued writes leave the value `==` to what it was, no render happens for it. Kavach's own `==` decides, so a `Float` state follows Kavach's rule for NaN.
- **Writes during a render** (in the component's own body) are a panic: `a state was written while rendering`. Write in handlers and effects.
- `first` is used only by the first render of that id. Later renders ignore it.

## 4.4 `use_ref`

`Ref<T>` has `get() -> T` and `set(value: T)`. A `set` takes effect at once, is seen by the next `get` in the same handler, and never causes a render. Unlike a state, a ref may be set in a component's body.

## 4.5 Effects and tasks

- **`use_effect`** runs `run(inputs)` after the render whose `show` ended, when `inputs` is not `==` to the inputs of its last run, and always after the first render of its id. Before running again, and when its component leaves the tree (4.7), it runs the last run's `cleanup` with that run's inputs. Effects run in tree order, children before parents, as React's do.
- **`use_task`** starts `work(inputs)` in a task (Kavach spec 9) after the render, when `inputs` changed. It gives `Load.Loading` until the task ends, then `Load.Done(value: value)`, `Load.Failed(error: error)` or `Load.Panicked(message: message)`, and a render happens when it ends. When `inputs` change, the render that sees the new inputs gives `Load.Loading` again; when they change before the old task ends, its result is dropped and never shown.
- **`use_interval`** calls `run` every `ms` milliseconds of the window's clock while its component is in the tree. Each call is like a handler: its writes are queued, and one render follows. In a test app the clock moves only by `Do.Wait` (9.2), so a `Wait(1000)` with a 300 ms interval calls `run` 3 times, in order.

```kavach
fn clock() -> roop.Node {
    const seconds = use_state(0)
    use_interval(1000, () => seconds.update(n => n + 1))
    p(children: [text(`{seconds.get()} s`)])
}
```

- **An effect that writes a state after every render** would never end. After 100 renders with no event between, it is a panic that says so.
- A panic in an effect's `run` or `cleanup`, in a `use_interval` run, or in a canvas's `draw` (7.5) is caught as a handler's is (5.1): `roop: panic in use_effect at <path>: <message>`, with the hook's name (`use_interval`) or `draw` in place of `use_effect`, and the program goes on.
- Handlers and effects run from `app.wait`, outside any `provide` block of the render, so `Name.current()` inside them sees what is provided around the loop (Kavach spec 3.12: a lambda reads the value where it is called). To use a provided value in a handler, read it in the component and let the lambda keep a copy.
- `type Load<T, E> = Loading | Done(value: T) | Failed(error: E) | Panicked(message: String)`.
- **In a real window, the app's worker runs the tasks.** A Kavach task ends when the function that started it returns, so `main` starts one worker that lives as long as the program, after `roop.open`. It runs every `use_task`, and wakes the window when a timer or an animation is due. A real window with a `use_task` and no worker is a panic that shows the line to add. A test app needs no worker, as it finishes tasks itself, and `app.work()` returns at once there. Kavach 1.1.0 adds `Tasks`, a value that owns tasks; then `roop.open` starts the worker itself, it stops when `app` drops, and this line goes.

```kavach
fn main() ! Error uses Window, Input, Clock {
    const app = try roop.open(title: "Shop")
    const _work = spawn app.work()
    provide App = app {
        while app.wait() { app.show(shop(key: "root")) }
    }
}
```
- A panic inside `work` is contained by its task (Kavach spec 5.6) and becomes `Load.Panicked` with the panic's message, whatever `E` is.

## 4.6 Lists and keys

A component that keeps state is called once per item with a key, React's `key`:

```kavach
fn todo_list(items: [Todo]) -> roop.Node {
    ul(children: [for item in items { todo_row(item, key: item.id) }])
}
```

The `for` inside the list literal is Kavach's (1.4); a list built with `push` in a plain `for` needs the same key.

- The key is an `Int` or a `String` (Kavach spec 3.11). The same key at the same place keeps the same state, so moving an item in the list keeps its state with it.
- A stateless element in a list tells siblings apart by `id` (1.3), which keeps focus, scroll position and text being typed with the right element.

## 4.7 Leaving the tree

After each `show`, the state of every hook id that the render didn't reach is dropped, and its effects' cleanups run. A component that comes back later starts from `first` again. When `wait` gives `false` (the window closed, or a test app's script ended), every remaining effect's cleanup runs, children before parents.

## 4.8 Provided values

Kavach's `provide Name = value { … }` (Kavach spec 3.12) is React's context. Nothing more is needed:

```kavach
type Theme {
    dark: Bool
}

fn themed_label(s: String) -> roop.Node {
    const theme = Theme.current() ?? Theme(dark: false)
    span(class: if theme.dark { "label-dark" } else { "label" }, children: [text(s)])
}
```

## 4.9 Details settled after the first corpus (2026-12-09)

- **An item `if` or `for` inside a list literal** (Kavach decision 0201) counts as an `if` branch or a `for` loop for the rules of hooks: a stateful component there needs `key:`. (Asked of Kavach to state in its spec 3.11.)
- **`get()` on an old handle.** A handle a lambda kept from an older render reads the value at the latest render, not at the render that made the lambda.
- **`use_interval`.** When `ms` changes between renders, the timer starts again from that render. With `ms` 0 or less it never runs. `run` is always the lambda of the latest render. All the calls that one moment of the clock makes (several intervals, or one interval several times in one `Wait`) are played in order, and their writes give one render, as one event's handlers do.
- **The path of a hook** in a panic message (`roop: panic in use_effect at <path>: …`) is the path (8.5) of the first element the hook's component renders.
