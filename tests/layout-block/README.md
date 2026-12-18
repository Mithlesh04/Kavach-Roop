# layout-block

Block layout: normal flow, margin collapsing, `min-` and `max-` sizes, `box-sizing`, percentages and auto margins, as the CSS standards say ([API 3](../../docs/api/03-layout-and-text.md)). Every case prints `app.layout()` ([API 9.3](../../docs/api/09-testing.md#93-dumps)).

Hand-worked cases (tier `core`) use only numbers that follow from the standards with Ahem text. Matrices with `expect_from = "web"` (tier `web`) carry an `html` twin and get their results from the web oracle ([format.md](../format.md#expected-results-from-the-web)). Roots that hold margins have `padding`, so no margin collapses through `body`.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [normal-flow/](normal-flow/README.md) | behaviour | 6 cases, 2 matrices | blocks stack; default h1 and p styles; text between blocks; float, table and the like refused |
| [margin-collapsing/](margin-collapsing/README.md) | behaviour | 5 cases, 2 tables, 3 matrices | siblings, parent and child, empty boxes, what stops it, through `body` |
| [min-max-sizes/](min-max-sizes/README.md) | behaviour | 1 case, 2 tables, 1 matrix | min and max widths and heights |
| [box-sizing/](box-sizing/README.md) | behaviour | 1 case, 1 table | content-box and border-box |
| [percentages/](percentages/README.md) | behaviour | 1 case, 1 table, 1 matrix | percentages of the containing block |
| [auto-margins/](auto-margins/README.md) | behaviour | 1 case, 1 table | centring with auto margins |
