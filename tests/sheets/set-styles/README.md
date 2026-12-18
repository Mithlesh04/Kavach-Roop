# roop.App.set_styles

`app.set_styles(sheets: [Sheet])` replaces the window's sheets, given first to `roop.open` or `test_app` ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). A changed sheet needs a new render ([4.1](../../../docs/api/04-state-and-hooks.md#41-the-render-loop)), so `wait` gives `true` once more. The cases call it from the loop after the first render, since a handler's lambda would keep a copy of `app`.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-swap-themes](basic-swap-themes.kav) | basic | positive | a light theme, then a dark one; two renders |
| [edges-empty-list](edges-empty-list.kav) | edges | positive | no sheets at all: back to the default `2em` |
