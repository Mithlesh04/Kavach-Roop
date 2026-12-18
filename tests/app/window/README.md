# roop.window

`window(title, width, height, modal = false, on_close, children)` is a second system window, owned by the main one. Putting it in the tree opens it; a render that leaves it out closes it. Its close button only calls `on_close` ([API 6.2](../../../docs/api/06-app-and-desktop.md#62-more-windows-the-window-element)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-opened-by-rendering](basic-opened-by-rendering.kav) | basic | positive | the window opens with the render that holds it |
| [basic-closed-by-leaving-out](basic-closed-by-leaving-out.kav) | basic | positive | `on_close` changes state, the next render leaves it out |
| [events-on-close-keeps-it-open](events-on-close-keeps-it-open.kav) | events | positive | the close button alone closes nothing |
| [layout-own-body](layout-own-body.kav) | layout | positive | its content in its own `body`, through `layout(window:)` |
| [edges-main-window-closing-ends-the-loop](edges-main-window-closing-ends-the-loop.kav) | edges | positive | the main window closing ends `wait`, runs cleanups, plays no more events |
| [misuse-without-on-close](misuse-without-on-close.kav) | misuse | negative | `on_close` is required |
| n/a | a11y | | the window's own accessibility tree has no dump call yet (`a11y` takes no `window:`) |
| [states-modal-blocks-the-owner](states-modal-blocks-the-owner.kav) | states | positive | a click on the owner of an open modal window reaches no handler; after it closes, one does |
