# Examples

Small apps written as a developer would write them. Each program here is a test case, run against Roop on every change, and prints what it shows.

| Example | What it shows |
|---|---|
| [A11y form](a11y-form.md) | A form built for screen readers first: every field named by `label(for_id:)` (or `label:` where there is no visible caption), a message with the `Alert` role, focus moved to the field that needs fixing, and decorative images left out with `alt: ""`. |
| [Accordion](accordion.md) | Questions whose answers open and close. |
| [Async loading](async-loading.md) | Data loaded in a task with `use_task(inputs, work)`, shown with a `match` on `Load`: `Loading` until the task ends, then `Done(value)` or `Failed(error)`. |
| [Chat view](chat-view.md) | A chat: a list of messages, a field named `Message` and a Send button in a flex row; Enter in the field also sends. |
| [Counter](counter.md) | The smallest app with state: a count in a paragraph and buttons that change it. |
| [Data table](data-table.md) | A sortable table. |
| [Drag and drop](drag-and-drop.md) | A drop zone for files: `on_drop: fn([roop.Dropped])` on any element gets what is dropped, `File(path)` or `Text(value)`, and a `match` keeps the files. |
| [Form record](form-record.md) | A form with many fields kept as one record: one `use_state(Profile())`, each field's `on_input` writing its own part with `d with { city: v }`, Save keeping a copy, and Reset writing the type's defaults back. |
| [Image gallery](image-gallery.md) | A photo gallery: one large `img` with `alt` text, a caption, and buttons that move through the photos, wrapping at both ends with `%`. |
| [Infinite list](infinite-list.md) | A feed that grows by a page of rows per Load more click, inside a scrolling box. |
| [Keyboard shortcuts](keyboard-shortcuts.md) | Shortcuts belong to menu items: `menu_item(label:, shortcut: "Ctrl+S", on_click:)` in a `menu_bar` that is a child of the root. |
| [Login form](login-form.md) | A sign-in form and its forgot-password form: fields named by `label(for_id:)`, controlled values (`value` and `on_input`), a check on submit with a message, Enter handled by the form's `on_key` (it bubbles up from the focused field), a disabled button, and a welcome view that replaces the form. |
| [Master detail](master-detail.md) | A list on one side and the picked item's details on the other. |
| [Modal dialog](modal-dialog.md) | A confirm dialog, two ways. |
| [Pagination](pagination.md) | A long list shown a page at a time: the page number in `use_state`, a slice of the list (`orders[start:start + page_size]`, cut to the list's end, Kavach spec 2.19), and Previous and Next buttons disabled at the ends. |
| [Responsive layout](responsive-layout.md) | A layout that changes with the window's width through `@media (max-width: …)` in a sheet. |
| [Search filter](search-filter.md) | A search box that filters a list as the person types: a controlled `input(kind: InputKind.Search)` whose `on_input` writes the query, and a list worked out from it on every render (or kept by `use_memo`). |
| [Settings page](settings-page.md) | A settings page: checkboxes, radios that share a `name`, a range slider, and a theme that follows the system's dark mode through `roop.prefs()` unless the person picks one. |
| [Shopping cart](shopping-cart.md) | A shop and its cart: products with `Decimal` prices, Add buttons that make a line or raise its quantity (`with`), Remove buttons, and an exact total. |
| [Stopwatch](stopwatch.md) | Timers: `use_interval(ms, run)`, a hook, calls `run` every `ms` milliseconds of the window's clock while its component is in the tree. |
| [Tabs](tabs.md) | Tabs: a row of buttons and one panel per tab, with the chosen index in `use_state`. |
| [Theme provide](theme-provide.md) | A theme passed down with Kavach's `provide Theme = … { … }` (React's context): a component deep inside reads `Theme.current()` and falls back with `??` when nothing is provided. |
| [Todo list](todo-list.md) | The classic list app: a field and an Add button, rows with a checkbox and a Delete button, filters, and a count of what is left. |
| [Wizard](wizard.md) | A form in steps, with Back, Next and Finish. |
