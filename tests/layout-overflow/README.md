# layout-overflow

What happens to content past a box's edges: the `overflow` values, scrolling with `Do.Scroll`, and `text-overflow` ([API 3.2, 3.3](../../docs/api/03-layout-and-text.md#32-what-is-supported)). Scroll bars are overlay bars and take no space, so `overflow` never changes a layout; it changes margins (a scroll container is a new formatting context), what can scroll, and where boxes are after a scroll.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [overflow-values/](overflow-values/README.md) | behaviour | 1 matrix, 2 tables | sizes kept, margins kept inside, computed x and y pairs |
| [scrolling/](scrolling/README.md) | behaviour | 2 cases, 1 table, 1 matrix | positions after `Do.Scroll`, limits, hidden and clip |
| [text-overflow/](text-overflow/README.md) | behaviour | 1 case, 1 matrix | `clip` and `ellipsis` |
