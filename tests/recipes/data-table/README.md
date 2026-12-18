# recipes/data-table

A sortable table. Roop has no `table` element and refuses `display: table`, so the table is a CSS grid of two columns: header buttons, then one span per cell. Each grid item is its own box, so the text dump has one line per cell, in tree order. Sorting is `sort_by` on the data, and a slice `[::-1]` turns the order round. API [2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), [3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported), [9.3](../../../docs/api/09-testing.md#93-dumps).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-sort-by-price](recipes-sort-by-price.kav) | recipes | positive | the Price header sorts cheapest first |
| [recipes-sort-orders.cases.toml](recipes-sort-orders.cases.toml) | recipes | positive, 5 rows | no sort, by name, a click again reverses, a new column starts from up |

Why a grid and not a table: [habits/html](../../habits/html/README.md) and [habits/css](../../habits/css/README.md).
