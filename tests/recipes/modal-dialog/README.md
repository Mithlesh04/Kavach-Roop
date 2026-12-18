# recipes/modal-dialog

A confirm dialog, two ways. As a modal `window` element: putting it in the tree opens it, leaving it out closes it, and its close button calls `on_close`, which writes the state that leaves it out; `app.windows()` lists the open windows' titles, the main one first ([API 6.2](../../../docs/api/06-app-and-desktop.md#62-more-windows-the-window-element)). Or drawn inside the window with the `dialog` element, which is controlled: it shows while `open` is `true`, `modal: true` shows it as `showModal()` does, and Escape calls `on_close`. API [9.3](../../../docs/api/09-testing.md#93-dumps).

`app.text()` is printed only once the dialog is closed.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-confirm-delete](recipes-confirm-delete.kav) | recipes | positive | open, confirm, the note is gone and the window closed |
| [recipes-cancel-keeps-the-note](recipes-cancel-keeps-the-note.kav) | recipes | positive | Cancel closes and keeps the notes |
| [recipes-close-button-calls-on-close](recipes-close-button-calls-on-close.kav) | recipes | positive | `Do.CloseWindow` calls `on_close` |
| [recipes-in-window-dialog-escape-closes](recipes-in-window-dialog-escape-closes.kav) | recipes | positive | a `dialog` element: Escape calls `on_close`; Delete removes the note |
