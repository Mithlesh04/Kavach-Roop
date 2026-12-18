# layout-grid

Grid layout as [CSS Grid 2](https://www.w3.org/TR/css-grid-2/) says, without subgrid and masonry ([API 3.2](../../docs/api/03-layout-and-text.md#32-what-is-supported)). Every case prints `app.layout()` ([API 9.3](../../docs/api/09-testing.md#93-dumps)).

Tables hold hand-worked rows (tier `core`); matrices with `expect_from = "web"` (tier `web`) carry an `html` twin. `gap` is an axis of the track-sizing, repeat and areas matrices rather than an item of its own.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [track-sizing/](track-sizing/README.md) | behaviour | 1 case, 1 table, 1 matrix | px, %, fr, auto, min-content, max-content, fit-content, minmax, gap |
| [repeat/](repeat/README.md) | behaviour | 1 table, 1 matrix | repeat(auto-fill) and repeat(auto-fit) |
| [auto-placement/](auto-placement/README.md) | behaviour | 1 table, 1 matrix | row, column and dense flow, spans |
| [line-placement/](line-placement/README.md) | behaviour | 1 case, 1 table, 1 matrix | line numbers, spans, negative and named lines |
| [areas/](areas/README.md) | behaviour | 2 cases, 1 matrix | grid-template-areas and grid-area |
| [alignment/](alignment/README.md) | behaviour | 2 cases, 1 matrix | justify and align: content, items, self |
| [implicit-tracks/](implicit-tracks/README.md) | behaviour | 2 cases, 1 matrix | grid-auto-rows, grid-auto-columns |
