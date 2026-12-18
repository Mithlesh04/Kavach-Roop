# roop.behaviour.block-auto-margins

In block flow, `auto` left and right margins take the space a block with a width leaves, so `margin: 0 auto` centres it. Auto margins are 0 when the width is `auto` or the box is wider than its parent, and `auto` top and bottom margins are always 0 (CSS 2 sections 10.3.3 and 10.6.3; [API 3.1](../../../docs/api/03-layout-and-text.md#31-the-rule)). Auto margins in flex and grid behave differently: [layout-flex/auto-margins](../../layout-flex/auto-margins/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-vertical-auto-is-zero](basic-vertical-auto-is-zero.kav) | basic | positive | `margin: auto` centres across only |
| [layout.cases.toml](layout.cases.toml) | layout | positive, 7 rows | centred, pushed right, too wide, auto width |
| n/a | misuse | | `auto` is a valid margin everywhere |
