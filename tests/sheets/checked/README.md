# css.selector.checked

`:checked` matches a checkbox or radio button whose `checked` is `true` at the last render ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), controlled values in [5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). A click calls `on_change`; the box shows checked only when the program gives `checked: true` back.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-checked-attribute](basic-checked-attribute.kav) | basic | positive | the box with `checked: true` matches, the other doesn't |
| [states-after-a-click](states-after-a-click.kav) | states | positive | a click, a state write, and the second render matches |
