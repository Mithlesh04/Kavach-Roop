# recipes/responsive-layout

A layout that changes with the window's width through `@media (max-width: …)` in a sheet. `Do.Resize` changes the window's size, which needs a render (API 4.1), and the sheet's rules follow. The `main` element is written `roop.main(...)`, never imported, as `main` is the program's entry. API [2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), [3.1](../../../docs/api/03-layout-and-text.md#31-the-rule), [9.2](../../../docs/api/09-testing.md#92-scripted-events-do), [9.3](../../../docs/api/09-testing.md#93-dumps).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-two-column-layout](recipes-two-column-layout.kav) | recipes | positive | the layout dump of a sidebar and a main area, worked by hand |
| [recipes-sidebar-hides-when-narrow](recipes-sidebar-hides-when-narrow.kav) | recipes | positive | at 280 px the sidebar is gone from the text dump |
| [recipes-row-becomes-column](recipes-row-becomes-column.kav) | recipes | positive | the computed `flex-direction` after each resize |
| [recipes-wide-again-shows-sidebar](recipes-wide-again-shows-sidebar.kav) | recipes | positive | wide again: the sidebar is back |

The narrow column layout is not dumped: `flex: 1` in a column whose height is `auto` depends on how a percentage basis resolves, which belongs to the web oracle (group `layout-flex/`), not to a hand-worked case.
