# roop.open

`roop.open(title, width = 800, height = 600, …) -> App ! UiError uses Window, Input, Clock` opens the main window and gives the `App` the render loop runs on ([API 6.1](../../../docs/api/06-app-and-desktop.md#61-opening-the-app)). A test app ([API 9.1](../../../docs/api/09-testing.md#91-the-test-app)) is the same `App`, so most of what `roop.open` does is checked through `test_app`; only a real window needs the `platform` tier.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-opens-a-window](basic-opens-a-window.kav) | basic | positive, platform | a real window, its title, the loop until it is closed |
| [forms-same-loop-on-a-test-app](forms-same-loop-on-a-test-app.kav) | forms | positive | the same loop runs on a test app |
| [forms-fake-window-clicks](forms-fake-window-clicks.kav) | forms | positive | mouse events from Kavach's fake window click a button twice |
| [events-fake-window-drops-files](events-fake-window-drops-files.kav) | events | positive | two files dropped on a window reach the element under them, as one drop |
| [fails-no-display](fails-no-display.kav) | fails | failure, platform | no window system gives `UiError.NoDisplay` |
| [misuse-pub-fn-without-uses-window](misuse-pub-fn-without-uses-window.kav) | misuse | negative | a `pub` function must say `uses Window, Input, Clock` |
| [misuse-open-without-try](misuse-open-without-try.kav) | misuse | negative | the call can fail, so it needs `try` |
| [misuse-missing-title](misuse-missing-title.kav) | misuse | negative | `title` has no default |
| n/a | layout | | the window's size as `body` is in [testing/test-app](../../testing/test-app/README.md) |
| n/a | stages | | nothing in `roop.open` is known while compiling |
