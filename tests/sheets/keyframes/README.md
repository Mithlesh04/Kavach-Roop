# css.at.keyframes

`@keyframes name { … }` with the `animation` property works as CSS says, timed by the window's clock ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), [2.6](../../../docs/api/02-styles.md#26-transitions-and-animations)). In a test app the clock is frozen and moves only by `Do.Wait` ([9.2](../../../docs/api/09-testing.md#92-scripted-events-do)), so a value partway through is exact, and an animation still running when the events run out doesn't keep `wait()` going. Under reduced motion the framework adds nothing; only a sheet's own `@media` rule changes the animation.

The cases use `linear` and `steps()` timing, whose values can be worked out by hand, and print the opacity after the loop ends.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-fade-in](basic-fade-in.kav) | basic | positive | halfway through a 400 ms fade |
| [values-animation.cases.toml](values-animation.cases.toml) | values | positive, 15 rows | start, partway, ended, `forwards`, delays, `backwards`, `reverse`, `alternate`, a second round, `steps()`, a name no `@keyframes` declares (runs nothing, not a compile error) |
| [edges-reduced-motion-adds-nothing](edges-reduced-motion-adds-nothing.kav) | edges | positive | reduced motion alone doesn't stop it |
| [mix-media-turns-it-off](mix-media-turns-it-off.kav) | mix | positive | the sheet's `@media` rule does |
