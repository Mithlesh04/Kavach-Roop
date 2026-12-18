# css.selector.focus-visible

`:focus-visible` matches when focus came from the keyboard, as browsers decide it ([API 5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard), [API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). Browsers also match it when a click focuses a field that takes typed text, and not when a click focuses a button, link, checkbox or other element. The cases set `letter-spacing`, whose initial value every element keeps, and read it with `app.style`. What `roop.focus` and `Do.Focus` count as is not in the API yet, so no case uses them here.

| Case | Category | Check | About |
|---|---|---|---|
| [states.matrix.toml](states.matrix.toml) | states | positive, 28 combinations | Tab, Tab after a click, a click and no focus × seven focusable elements |
