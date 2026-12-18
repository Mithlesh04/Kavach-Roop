# Specificity and order

When two rules of the window's sheets set one property of one element, the more specific selector wins, and between equals the later rule wins: later in one sheet, or in a later sheet ([API 2.4](../../../docs/api/02-styles.md#24-which-declaration-wins), specificity as Selectors 4 counts it: ids, then classes and pseudo-classes, then elements). Item `roop.behaviour.specificity`.

The matrix writes each pair of rules in both places, one sheet and two sheets, so every pair is checked against both kinds of order. The element is `button#save.btn.primary` alone in `div.toolbar`; the first rule makes it red, the second blue.

| Case | Category | Check | About |
|---|---|---|---|
| [values-order.matrix.toml](values-order.matrix.toml) | values | positive, matrix: 19 pairs × 2 places, full | which of two rules wins, by specificity, then by order |
