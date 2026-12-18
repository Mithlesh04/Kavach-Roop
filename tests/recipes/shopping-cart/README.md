# recipes/shopping-cart

A shop and its cart: products with `Decimal` prices, Add buttons that make a line or raise its quantity (`with`), Remove buttons, and an exact total. Money is a `Decimal`, which prints with its places (Kavach spec 1.11), so `2.50` stays `2.50`. API [1.5](../../../docs/api/01-elements.md#15-components), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [9.3](../../../docs/api/09-testing.md#93-dumps).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-add-two-items](recipes-add-two-items.kav) | recipes | positive | Tea and Cake: total 6.75 |
| [recipes-cart-scripts.cases.toml](recipes-cart-scripts.cases.toml) | recipes | positive, 5 rows | empty cart, same item twice, remove, remove the last, three of one |
| [recipes-copy-coupon-code](recipes-copy-coupon-code.kav) | recipes | positive | Ctrl+A, Ctrl+C in a readonly field and Ctrl+V in another, through the test app's own clipboard |

The total is a `p`, so the text dump has a blank line before it (`innerText`).

The totals multiply a price by `Decimal(qty)`. Kavach spec 2.1 says `+` keeps the larger scale; for `*` the cases take the sum of the scales (2 + 0), as spec 2.1's `price * 0.18` example shows (3.5982), so `2.50 * 2` prints `5.00`.
