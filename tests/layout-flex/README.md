# layout-flex

Flex layout, every flexbox property as [CSS Flexbox 1](https://www.w3.org/TR/css-flexbox-1/) and CSS Box Alignment 3 say ([API 3.2](../../docs/api/03-layout-and-text.md#32-what-is-supported)). Every case prints `app.layout()` ([API 9.3](../../docs/api/09-testing.md#93-dumps)).

Tables hold hand-worked rows whose numbers follow from the flex algorithm (tier `core`). Matrices with `expect_from = "web"` (tier `web`) carry an `html` twin and cover the combinations, pairwise or 3-wise; some read their keyword axes from the catalog's `samples`.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [alignment/](alignment/README.md) | behaviour | 2 cases, 2 tables, 1 matrix | direction, wrap, justify-content, align-items, align-content, gap |
| [flexing/](flexing/README.md) | behaviour | 3 tables, 1 matrix | flex-grow, flex-shrink, flex-basis, the min-content clamp |
| [align-self/](align-self/README.md) | behaviour | 1 case, 1 table, 1 matrix | one item aligned against align-items |
| [order/](order/README.md) | behaviour | 1 case, 1 table | placed by order, dumped in tree order |
| [auto-margins/](auto-margins/README.md) | behaviour | 1 table | auto margins take free space first |
| [reverse/](reverse/README.md) | behaviour | 1 table, 1 matrix | row-reverse, column-reverse, wrap-reverse |
| [nested/](nested/README.md) | behaviour | 1 case, 1 matrix | flex containers inside flex items |
| [text-items/](text-items/README.md) | behaviour | 1 case, 1 matrix | items holding Ahem text: shrinking and wrapping |
| [overflow/](overflow/README.md) | behaviour | 1 case, 1 matrix | items that don't fit, safe alignment |
