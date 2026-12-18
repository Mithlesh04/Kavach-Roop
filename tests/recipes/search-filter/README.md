# recipes/search-filter

A search box that filters a list as the person types: a controlled `input(kind: InputKind.Search)` whose `on_input` writes the query, and a list worked out from it on every render (or kept by `use_memo`). The box is named with `label:`, so the a11y dump calls it a `searchbox` with that name and its value. API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks), [5.3](../../../docs/api/05-events-and-input.md#53-form-controls), [9.3](../../../docs/api/09-testing.md#93-dumps).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-filter-as-you-type](recipes-filter-as-you-type.kav) | recipes | positive | "an" leaves Banana and Mango |
| [recipes-ignores-case](recipes-ignores-case.kav) | recipes | positive | "AP" finds Apple |
| [recipes-no-matches](recipes-no-matches.kav) | recipes | positive | a No matches line |
| [recipes-backspace-widens](recipes-backspace-widens.kav) | recipes | positive | Backspace twice widens the list |
| [recipes-filter-with-memo](recipes-filter-with-memo.kav) | recipes | positive | `use_memo` filters once per query |

`on_change` instead of `on_input`, which filters only when the field loses focus, is [habits/react/misuse-on-change-per-key](../../habits/react/misuse-on-change-per-key.kav).
