# Dialogs

Dialogs, file pickers and message boxes are Kavach's `std.app` ([Kavach spec 14.30](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/14-standard-library/30-app.md)), called from a handler; the framework adds nothing ([API 6.4](../../../docs/api/06-app-and-desktop.md#64-dialogs-files-and-the-clipboard)). They show a window, so they need `Window`. In a test app a dialog shows nothing and cancels at once: `none`, or `false` for `confirm`. An in-window `dialog` element is in [recipes/modal-dialog](../../recipes/modal-dialog/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-fake-window-cancels](basic-fake-window-cancels.kav) | basic | positive, `kavach test` | a handler's `open_file` gives `none` with the fake window |
| [basic-confirm-cancels-in-a-test-app](basic-confirm-cancels-in-a-test-app.kav) | basic | positive | `confirm` gives `false` in a test app, so nothing is deleted |
| [misuse-pub-fn-without-uses-window](misuse-pub-fn-without-uses-window.kav) | misuse | negative | a `pub` component whose handler shows a message box must say `uses Window` |
| n/a | platform | | a real dialog waits for a person, so it has no case until platform runs can answer dialogs |
