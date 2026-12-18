# css.animation

`animation` runs a sheet's `@keyframes` on an element: name, duration, timing function, delay, count, direction, fill mode and play state ([API 2.6](../../../docs/api/02-styles.md#26-transitions-and-animations)). It starts when the element is first shown. The test app's clock moves only by `Do.Wait`, so a linear animation's values are exact. Under `prefers-reduced-motion: reduce`, animations stop only where a sheet's `@media` rule says so.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-keyframes-halfway](basic-keyframes-halfway.kav) | basic | positive | 0px to 200px over 200ms is 100px at 100ms |
| [basic-reduced-motion-is-the-sheets-choice](basic-reduced-motion-is-the-sheets-choice.kav) | basic | positive | with reduced motion, only the bar a `@media` rule names stops |
| [misuse-duration-without-unit](misuse-duration-without-unit.kav) | misuse | negative | `animation-duration: 200` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 13 rows | start, end, fill modes, delay, rounds, alternate, reverse, infinite, paused, `none` |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | duration × timing × count × direction × fill × time read, pairwise |
