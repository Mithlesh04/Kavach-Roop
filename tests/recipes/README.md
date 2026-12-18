# recipes

Small real apps, written as a good developer would write them with roop: a counter, a todo list, a sign-in form, a settings page, a cart, and more. Each case is a script: the program's own render loop runs in a test app (API [9.1](../../docs/api/09-testing.md#91-the-test-app)), scripted events play what a person does, and the dumps after them are the expected output. They are the cases that teach AI models whole apps, so each one does one real task the idiomatic way.

The `Item:` of a case is `roop.recipes.<topic>`, and its category is `recipes`. **Nothing here has been run**: every expected line is worked out from the [API](../../docs/api/README.md) and the HTML and CSS standards.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [counter](counter/README.md) | recipes | 6 | `use_state`, `update`, keyboard presses, two counters, a limit |
| [stopwatch](stopwatch/README.md) | recipes | 2 | `use_interval` on the test clock; a timer stopped by leaving the tree |
| [todo-list](todo-list/README.md) | recipes | 7 | add with Enter or a button, toggle, delete, filters, keyed rows, clear done |
| [login-form](login-form/README.md) | recipes | 8 | labelled fields, a check on submit, `form(on_submit:)` and Enter, a disabled button, the forgot-password form |
| [settings-page](settings-page/README.md) | recipes | 6 | checkboxes, radios, a range slider, a language `select`, dark mode from `roop.prefs()` |
| [search-filter](search-filter/README.md) | recipes | 5 | a list filtered as the person types; `use_memo` |
| [master-detail](master-detail/README.md) | recipes | 5 | a list and the picked item's details |
| [tabs](tabs/README.md) | recipes | 6 | hidden panels keep their state, removed ones don't; arrow keys; `tab` roles and `selected` |
| [accordion](accordion/README.md) | recipes | 7 | controlled `details` and `summary`; buttons with one answer open and `expanded` |
| [modal-dialog](modal-dialog/README.md) | recipes | 4 | a modal `window` element, and an in-window `dialog` closed with Escape |
| [wizard](wizard/README.md) | recipes | 5 | steps with Back and Next; answers in one record |
| [data-table](data-table/README.md) | recipes | 6 (5 table rows) | a CSS grid table sorted by its header buttons |
| [pagination](pagination/README.md) | recipes | 4 | pages of a list; Previous and Next disabled at the ends |
| [infinite-list](infinite-list/README.md) | recipes | 2 | 5000 rows loaded by Load more (`stress` tier); scrolling |
| [chat-view](chat-view/README.md) | recipes | 5 | messages, a field and Send; text is never markup; kept scrolled to the newest message |
| [shopping-cart](shopping-cart/README.md) | recipes | 7 (5 table rows) | `Decimal` prices, quantities, an exact total; a coupon code copied and pasted |
| [async-loading](async-loading/README.md) | recipes | 5 | `use_task`: Loading, Done, Failed, Panicked; reload and retry |
| [theme-provide](theme-provide/README.md) | recipes | 5 | a theme passed down with `provide` |
| [keyboard-shortcuts](keyboard-shortcuts/README.md) | recipes | 4 | menu items with shortcuts; a checked item; a disabled one |
| [drag-and-drop](drag-and-drop/README.md) | recipes | 3 | files dropped on a drop zone |
| [image-gallery](image-gallery/README.md) | recipes | 3 | one photo at a time, wrapping; thumbnails |
| [form-record](form-record/README.md) | recipes | 3 | a form kept as one record changed with `with`; props records |
| [responsive-layout](responsive-layout/README.md) | recipes | 4 | `@media` and `Do.Resize`; a layout dump worked by hand |
| [a11y-form](a11y-form/README.md) | recipes | 5 | names, an alert, focus on the field to fix, the no-name warning |

## How the dumps are chosen

A wrong expected line trains a model wrongly, so each case prints only dumps whose every line the API settles:

- **`app.text()`** is the DOM's `innerText`: a `p` gives a blank line before and after itself, other blocks (headings, list items, flex and grid items, buttons in a flex row) one line break, and breaks at the start and end are dropped. A text field's value is never in it. Lists set `list-style: none` and summaries `list-style: none`, so no marker is printed.
- **`app.a11y()`** follows WAI-ARIA, HTML-AAM and AccName: generic elements (`div`, `span`, a `label` element, an unnamed `form`) are left out with their children at their level, a heading's or paragraph's text is a child line, a button's is not. States are written in the order `focused`, `disabled`, `checked`, `mixed`, `expanded`, `selected`, `required`, `invalid`, `readonly`, `protected`, and `value="…"` only when the value isn't empty.
- **`app.layout()`** only with a reset sheet, where every box can be worked out by hand.
- **`app.renders()`** only where every event changes state.
- Text is short enough never to wrap: with Ahem at 16 px, a 400 px line holds 25 characters.

Newer recipes build children with `if` and `for` inside the list literal ([Kavach decision 0201](https://github.com/Mithlesh04/kavach/blob/main/docs/decisions/0201-if-and-for-in-list-literals.md)), as developers will write them; older ones push to a list first, which stays valid.

## Not covered yet

- Loading more rows when a scroll nears the end: no call reads an element's scroll position.
