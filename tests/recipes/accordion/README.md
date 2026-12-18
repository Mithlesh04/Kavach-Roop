# recipes/accordion

Questions whose answers open and close. Two ways: HTML's `details` and `summary`, which are controlled ([API answers A5](../../../docs/api/01-elements.md#13-attributes-every-element-takes)): a click, Enter or Space on the `summary` calls `on_toggle(!open)`, and the details opens only when the program gives `open: true` back; or buttons with `hidden:` answers and one `use_state`, when only one answer may be open. API [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [8.3](../../../docs/api/08-accessibility.md#83-what-is-left-out).

The sheet sets `summary { list-style: none }`, so no disclosure triangle is drawn and none can appear in the text dump. Each `question` keeps its own state, so the root is a hook and takes a key.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-details-opens-on-click](recipes-details-opens-on-click.kav) | recipes | positive | a click on a summary opens its details through `on_toggle` |
| [recipes-details-open-independently](recipes-details-open-independently.kav) | recipes | positive | each question has its own state: both open after two clicks |
| [recipes-details-keyboard-toggle](recipes-details-keyboard-toggle.kav) | recipes | positive | Tab to a summary, Enter opens, Enter closes |
| [recipes-details-stays-closed-without-state](recipes-details-stays-closed-without-state.kav) | recipes | positive | `open: false` given back keeps it closed, as a controlled input does |
| [recipes-one-open-at-a-time](recipes-one-open-at-a-time.kav) | recipes | positive | buttons and hidden answers, one open |
| [recipes-click-again-closes](recipes-click-again-closes.kav) | recipes | positive | a second click closes the answer |
| [recipes-expanded-buttons-from-a-list](recipes-expanded-buttons-from-a-list.kav) | recipes | positive | `for` inside a list literal; each button says `expanded` while its answer shows |
