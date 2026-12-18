# recipes/master-detail

A list on one side and the picked item's details on the other. The selection is one `use_state` holding an id (`Int?`, `none` before a pick) or an index, and the detail is worked out from it on every render. API [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard), [9.3](../../../docs/api/09-testing.md#93-dumps).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-pick-a-contact](recipes-pick-a-contact.kav) | recipes | positive | a click shows the contact's details |
| [recipes-nothing-picked-yet](recipes-nothing-picked-yet.kav) | recipes | positive | `none` at first: Pick a contact |
| [recipes-keyboard-pick](recipes-keyboard-pick.kav) | recipes | positive | Tab, Tab, Enter |
| [recipes-next-contact-wraps](recipes-next-contact-wraps.kav) | recipes | positive | Next wraps from the last to the first |
| [recipes-remove-the-picked-one](recipes-remove-the-picked-one.kav) | recipes | positive | removing the shown contact empties the detail |
