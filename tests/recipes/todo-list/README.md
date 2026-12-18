# recipes/todo-list

The classic list app: a field and an Add button, rows with a checkbox and a Delete button, filters, and a count of what is left. It shows a list of records in `use_state`, `update` with `map`, `filter` and `with`, Enter handled by `on_key`, rows made with `map` (stateless) or with a `for` loop and `key:` (rows that keep state), and a sheet that lays rows out with flex. API [1.4](../../../docs/api/01-elements.md#14-children), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [4.6](../../../docs/api/04-state-and-hooks.md#46-lists-and-keys), [5.3](../../../docs/api/05-events-and-input.md#53-form-controls).

The cases print `app.text()`. Rows are flex boxes and lists have `list-style: none`, so each span and button label is a line of its own and no list marker is printed. Each dump is taken when the field is empty, so no typed text appears in it.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-add-with-enter](recipes-add-with-enter.kav) | recipes | positive | type, Enter adds and clears |
| [recipes-add-with-button-trims](recipes-add-with-button-trims.kav) | recipes | positive | the Add button, spaces trimmed |
| [recipes-empty-draft-adds-nothing](recipes-empty-draft-adds-nothing.kav) | recipes | positive | Enter and Add on an empty field: no change |
| [recipes-toggle-and-delete](recipes-toggle-and-delete.kav) | recipes | positive | tick one, delete another, the count follows |
| [recipes-filter-active-and-done](recipes-filter-active-and-done.kav) | recipes | positive | All, Active, Done; a dump after each render |
| [recipes-keyed-rows-keep-their-star](recipes-keyed-rows-keep-their-star.kav) | recipes | positive | rows with state, keyed by id, keep it when a row above goes |
| [recipes-clear-done](recipes-clear-done.kav) | recipes | positive | one update takes every done task out |

Calling a row that keeps state inside `map` is refused: [habits/react/misuse-hook-in-map](../../habits/react/misuse-hook-in-map.kav).
