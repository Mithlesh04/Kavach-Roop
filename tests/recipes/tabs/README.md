# recipes/tabs

Tabs: a row of buttons and one panel per tab, with the chosen index in `use_state`. Two ways to show the chosen panel, with different results for state inside panels: render every panel and hide the others with `hidden:` (their state stays), or build only the chosen one (the others leave the tree and their state is dropped, API 4.7). API [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes), [4.7](../../../docs/api/04-state-and-hooks.md#47-leaving-the-tree), [5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard), [8.3](../../../docs/api/08-accessibility.md#83-what-is-left-out).

Most cases use plain buttons; [recipes-tab-roles-and-selected](recipes-tab-roles-and-selected.kav) gives them `role: Role.Tab` and `selected:`, inside a `Tablist`, as a screen reader expects.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-switch-tab](recipes-switch-tab.kav) | recipes | positive | a click shows the Billing panel; hidden panels are not in the a11y tree |
| [recipes-first-tab-by-default](recipes-first-tab-by-default.kav) | recipes | positive | the first panel at start; hidden panels give no text |
| [recipes-hidden-panel-keeps-state](recipes-hidden-panel-keeps-state.kav) | recipes | positive | a hidden panel keeps its checkbox state |
| [recipes-removed-panel-forgets-state](recipes-removed-panel-forgets-state.kav) | recipes | positive | a panel left out of the tree starts again |
| [recipes-arrow-keys-move-between-tabs](recipes-arrow-keys-move-between-tabs.kav) | recipes | positive | ArrowRight picks and focuses the next tab, wrapping |
| [recipes-tab-roles-and-selected](recipes-tab-roles-and-selected.kav) | recipes | positive | `tablist`, `tab` with `selected`, a named `tabpanel`; a `for` in the list literal |
