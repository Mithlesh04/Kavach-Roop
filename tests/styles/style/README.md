# roop.style

`roop.style(...)` makes a `roop.Style` from values known only while the program runs. Each CSS property is a named argument, with `-` made `_`, and a typed value: `roop.Length` from `px`, `pct`, `em`, `rem`, `vw`, `vh`, `auto()`; `roop.Color` from `rgb`, `rgba`, `hex`; a union per keyword property. `a.merge(b)` joins two styles, `b` winning where both set a property ([API 2.2](../../../docs/api/02-styles.md#22-values-known-only-while-running-uistyle)).

Each property's values through `style(...)` are in the group's [values-style.cases.toml](../values-style.cases.toml), and `css"…" == style(...)` in [forms-agree.cases.toml](../forms-agree.cases.toml).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-progress-bar](basic-progress-bar.kav) | basic | positive | a bar's width from a `Float` worked out while running |
| [basic-and-later-wins](basic-and-later-wins.kav) | basic | positive | `card.merge(style(width: …))` overrides the width and keeps the radius |
| [forms-and-order.cases.toml](forms-and-order.cases.toml) | forms | positive, 6 rows | which side of `and` wins, what each side keeps, a chain of three |
| [misuse-int-to-px](misuse-int-to-px.kav) | misuse | negative | an `Int` passed to `px` is `type-mismatch`; the fix is `px(Float(width))` |
| [misuse-unknown-argument](misuse-unknown-argument.kav) | misuse | negative | `style(colour: …)` is `arguments`; the fix is `color` |
