# 6. The app and the desktop

## 6.1 Opening the app

```kavach
fn open(title: String, width: Int = 800, height: Int = 600, min_width: Int = 0, min_height: Int = 0,
        resizable: Bool = true, styles: [Sheet] = [], fonts: [Font] = [], on_link: (fn(String))? = none) -> App ! UiError uses Window, Input, Clock
```

- It opens the main window, centred on the main monitor, and gives the `App` the render loop runs on (4.1). `Clock` is for the app's worker, which waits between timers (4.5).
- `UiError` is `NoDisplay` (no window system, as on a server), `NoGpu` never. A window is drawn by the GPU, or by the system's software GPU where there is no other; where there is none at all, by the CPU. It keeps the way it opened with. Both draw the same picture.
- When the main window closes, `app.wait()` gives `false`, every other window closes, and every effect's cleanup runs.
- `a(href: …)` calls `on_link` with the link when clicked. With no `on_link`, a link does nothing. The framework never opens a browser or a file on its own.

## 6.2 More windows: the `window` element

A window is an element. Putting it in the tree opens it, and leaving it out closes it:

```kavach
fn root() -> roop.Node {
    const settings_open = use_state(false)
    let kids = [button(id: "open", on_click: () => settings_open.set(true), children: [text("Settings")])]
    if settings_open.get() {
        kids.push(window(title: "Settings", width: 300, height: 200, on_close: () => settings_open.set(false), children: [settings_page()]))
    }
    div(children: kids)
}
```

- `window(title, width, height, modal: Bool = false, on_close: fn(), children)` is a separate system window, owned by the main window. Its content is laid out in its own window, as its own `body` (3.1).
- Its close button calls `on_close`. The window stays open until a render leaves it out.
- `modal: true` makes it modal to its owner, as Kavach's `modal` (Kavach spec 14.22.3).
- A `window` element anywhere in the tree is a window; where it is written doesn't change its layout or its parent's.

## 6.3 Menus and the tray

- `menu_bar(children: [menu(...)])`, a child of the root, is the window's menu bar: the system's own on macOS (in the app menu's place) and on Windows; drawn by the framework on Linux, above the window's body and outside its size.
- `window`, `menu_bar`, `menu`, `menu_item`, `context_menu` and `tray` have no box in the window's layout, and `app.layout()` leaves them out (9.3). They take only their own attributes, not those of 1.3.
- `menu(label: String, children: [...])` holds `menu_item(label, shortcut: String = "", disabled: Bool = false, checked: Bool? = none, on_click: fn())`, `menu_separator()` and nested `menu`s.
- A shortcut is written `"Ctrl+S"`. `Ctrl` means Cmd on macOS. It works while any window of the app has focus.
- A `menu_item` with `disabled: true` is shown greyed; picking it calls nothing.
- `context_menu(children: [menu_item...], target: roop.Node)` lays out `target` in its own place, as if `context_menu` weren't there, and shows the menu where the secondary button was released over `target`. In a test app, `Do.RightClick` on the target opens it and `Do.Menu(path: "<label>")` picks from it (9.2).
- `tray(icon: Bytes, tooltip: String, children: [menu_item...], on_click: fn())` is an icon in the system tray (the menu bar's right side on macOS). In a test app, `Do.Tray` clicks it and `Do.Menu(path: "tray/<label>")` picks from its menu.
- A `window` with `modal: true` blocks its owner: pointer and key events on the owner reach no handler while it is open, as an `inert` page on the web.

## 6.4 Dialogs, files and the clipboard

A handler calls Kavach's own modules for these. The framework adds nothing:

| Need | Call (Kavach spec) | Capability |
|---|---|---|
| Open or save a file, pick a folder | `std.app`'s `open_file`, `save_file`, `pick_folder`, with `Filter`s (14.30) | `Window` |
| A message, or a yes-or-no question | `std.app`'s `message`, `confirm` (14.30) | `Window` |
| Copy and paste from code | `std.clipboard` (14.17) | `Clipboard` |
| Read and write the chosen file | `std.fs` | `Fs` |

A dialog waits for the person, so while it is open the window shows its last render. In a test app, as under `kavach test` with `Window` faked, a dialog shows nothing and the person cancels: `none`, or `false` for `confirm`. Notifications wait for Kavach (its to-do item for the UI framework).

Text fields cut, copy and paste with the system's shortcuts by themselves (5.5), so `roop` asks for `Clipboard` in its own `kavach.toml`. A test app has its own clipboard instead, empty at the start: copy and cut fill it, and paste reads it (9.2).

## 6.5 Drag and drop

`on_drop: fn([roop.Dropped])` on any element takes files or text dropped from other apps: `type Dropped = File(path: String) | Text(value: String)`. While something is dragged over the element, it matches the `:drop-target` selector, the one selector the framework adds to CSS. Dragging from the app to other apps is `drag_source(data: roop.Dropped, children: [...])`. It has no box of its own and no role: its children are laid out in its place, as with `display: contents`. In a real window, files dropped from the system go to the element under the place they were dropped, all files of one drop together; text dropped from other apps doesn't come yet, and on Wayland nothing dropped comes (Kavach gives no drops there). In a test app, `Do.DragOver(target: target, items: items)` holds items over an element, `Do.Drop` drops them, and `Do.DragOut(target: target)` drags a `drag_source` out of the window, which `app.dragged_out()` then lists.

A platform case (tier `platform`) runs a real window; its runner closes the main window after the case's script, so `app.wait()` gives `false`.

## 6.6 System settings

`roop.prefs() -> Prefs` gives the system's settings as Kavach's `window.preferences()` reads them: `dark: Bool`, `accent: Color`, `high_contrast: Bool`, `reduced_motion: Bool`, `text_scale: Float`. A change renders again. In sheets:

| Setting | Media feature it sets |
|---|---|
| `dark` | `prefers-color-scheme: dark`, otherwise `light` |
| `high_contrast` | `prefers-contrast: more`, otherwise `no-preference` |
| `reduced_motion` | `prefers-reduced-motion: reduce`, otherwise `no-preference` |
| `text_scale` | The root element's font size: `16px × text_scale`, so `rem` and the default text grow with it |
| `accent` | CSS's `AccentColor` keyword and `accent-color`'s `auto` |

## 6.7 What the package may do

The `roop` package asks for `Window`, `Input` (a window's keys and mouse), `Clock` (waiting for timers) and `Clipboard`, and nothing else. It never reads or writes files, opens network connections, runs programs, or turns text into code. A program grants these in its `kavach.toml`, `roop = { …, can = ["Window", "Input", "Clock", "Clipboard"] }`, and `kavach audit` shows them.
