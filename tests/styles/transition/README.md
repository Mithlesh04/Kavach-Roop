# css.transition

`transition` makes a property change over time instead of at once: which property, how long, the timing function and a delay ([API 2.6](../../../docs/api/02-styles.md#26-transitions-and-animations)). The test app's clock is frozen and moves only by `Do.Wait` ([API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do)), so a linear transition's value halfway is exact. The cases start each transition with a hover on a fixed 400 × 300 area, so the pointer never leaves it while the box changes.

Every animatable property's transition is in the group's [animate.matrix.toml](../animate.matrix.toml).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-halfway](basic-halfway.kav) | basic | positive | 100px to 200px over 200ms is 150px at 100ms |
| [misuse-time-without-unit](misuse-time-without-unit.kav) | misuse | negative | `transition: width 200` is `literal/css-bad-value` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 12 rows | start, quarter, waits that add up, end, seconds, delay, 0s, another property, `all`, `none` |
| [combos.matrix.toml](combos.matrix.toml) | combos | positive, matrix, web | property × duration × timing function × time read, pairwise |
