# roop.behaviour.normal-flow

Block boxes in normal flow: each starts on a new line, below the one before, and is as wide as its containing block unless it sets a width. Text beside block children goes on its own lines. The framework lays them out as the CSS 2 visual formatting model says ([API 3.1, 3.2](../../../docs/api/03-layout-and-text.md#31-the-rule)); dumps are [API 9.3](../../../docs/api/09-testing.md#93-dumps).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-stacked-boxes](basic-stacked-boxes.kav) | basic | positive | three divs stack; one sets a width |
| [basic-heading-defaults](basic-heading-defaults.kav) | basic | positive | h1 and p with the HTML standard's default font size and margins |
| [layout-box-model.matrix.toml](layout-box-model.matrix.toml) | layout | positive, matrix, web | width × padding × border × margin, pairwise |
| [mix-text-between-blocks](mix-text-between-blocks.kav) | mix | positive | text, a block, text: three lines |
| [edges-empty-div](edges-empty-div.kav) | edges | positive | an empty div is 0 px tall |
| [edges-hidden-takes-no-space](edges-hidden-takes-no-space.kav) | edges | positive | `hidden: true` leaves the box out |
| [misuse-float-left](misuse-float-left.kav) | misuse | negative | `float` is `css-unsupported` |
| [misuse-refused-layouts.matrix.toml](misuse-refused-layouts.matrix.toml) | misuse | negative, matrix | table, run-in, ruby, subgrid and masonry, read from the catalog's `refused` list |
