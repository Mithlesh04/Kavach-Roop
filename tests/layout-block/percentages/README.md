# roop.behaviour.percentages

A percentage is of the containing block: `width`, every `padding` and every `margin` (the vertical ones too) are of its width; `height` is of its height when that height is definite, and acts as `auto` when it isn't (CSS 2 sections 8.3, 8.4, 10.2, 10.5). The root's containing block is `body`, the 400x300 window ([API 3.1](../../../docs/api/03-layout-and-text.md#31-the-rule)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-height-of-an-auto-parent](basic-height-of-an-auto-parent.kav) | basic | positive | `height: 50%` in an auto-height parent is auto |
| [layout-of-the-containing-block.cases.toml](layout-of-the-containing-block.cases.toml) | layout | positive, 7 rows | width, height, padding, margin and max-width in a 200x100 parent |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | eight properties × four percentages × parents × padding, pairwise |
| n/a | misuse | | negative padding and the like are in `styles/` |
