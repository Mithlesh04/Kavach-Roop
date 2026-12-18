# recipes/theme-provide

A theme passed down with Kavach's `provide Theme = … { … }` (React's context): a component deep inside reads `Theme.current()` and falls back with `??` when nothing is provided. The theme picks a class, and the cases check the class's colour with `app.style`, which gives what a browser's `getComputedStyle` gives. API [4.8](../../../docs/api/04-state-and-hooks.md#48-provided-values), [9.3](../../../docs/api/09-testing.md#93-dumps); Kavach spec 3.12.

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-toggle-dark](recipes-toggle-dark.kav) | recipes | positive | a state flips the provided theme |
| [recipes-default-without-provide](recipes-default-without-provide.kav) | recipes | positive | nothing provided: the fallback |
| [recipes-provide-around-show](recipes-provide-around-show.kav) | recipes | positive | `provide` around `app.show` in `main` |
| [recipes-inner-provide-wins](recipes-inner-provide-wins.kav) | recipes | positive | an inner `provide` for one part of the page |
| [recipes-theme-from-system](recipes-theme-from-system.kav) | recipes | positive | the theme follows `roop.prefs()` |

No hook is called inside a `provide` block in these cases: hooks are called first, then the block builds the tree.
