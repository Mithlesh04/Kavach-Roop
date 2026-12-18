# roop.behaviour.keys

A component that keeps state is called once per item with a key, React's `key`: `rows.push(todo_row(item, key: item.id))` in a `for` loop, or `[for item in items { todo_row(item, key: item.id) }]` in a list literal (Kavach spec 2.2). The key is an `Int` or a `String`; the same key at the same place keeps the same state, so a row's state moves with it when the list changes. A key that is the row's position keeps state by position instead. API [4.6](../../../docs/api/04-state-and-hooks.md#46-lists-and-keys), [1.4](../../../docs/api/01-elements.md#14-children); Kavach spec [3.11](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/03-functions.md#311-hooks).

| Case | Category | Check | About |
|---|---|---|---|
| [script-the-list-changes.cases.toml](script-the-list-changes.cases.toml) | script | positive, 5 rows | reversed, moved, a row inserted before, a row removed before, the row itself removed |
| [forms-list-literal-for.cases.toml](forms-list-literal-for.cases.toml) | forms | positive, 5 rows | the rows made by a `for` in a list literal: after an item, with a `const`, under an `if`, after an item `if`, in an inner list |
| [edges-a-position-key-moves-state](edges-a-position-key-moves-state.kav) | edges | positive | keyed by position, the state stays at the place |
| [misuse-a-row-without-a-key](misuse-a-row-without-a-key.kav) | misuse | negative | no key in a `for` loop |
| [misuse-list-literal-for-without-a-key](misuse-list-literal-for-without-a-key.kav) | misuse | negative | no key in a list literal's `for` |
| [misuse-a-stateful-row-in-map](misuse-a-stateful-row-in-map.kav) | misuse | negative | a stateful row in `map`'s lambda, even with a key |

Rows print their state from their own bodies, so each render prints `--` and then one line per row in order. Ids that tell stateless siblings apart (4.6's last rule) keep focus and typed text, and are cases of the `focus` and `input` groups.
