# roop.prefs

`roop.prefs() -> Prefs` gives the system's settings: `dark`, `accent`, `high_contrast`, `reduced_motion`, `text_scale`. A change renders again, and a sheet's `@media (prefers-…)` rules follow the same values ([API 6.6](../../../docs/api/06-app-and-desktop.md#66-system-settings)). A test app takes them as `prefs:`, and `Do.Prefs` changes them.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-dark-from-test-app](basic-dark-from-test-app.kav) | basic | positive | `test_app(prefs: Prefs(dark: true))` |
| [script-change-renders-again](script-change-renders-again.kav) | script | positive | `Do.Prefs` renders again with the new value |
| [inputs-media-queries.cases.toml](inputs-media-queries.cases.toml) | inputs | positive, 6 rows | `prefers-color-scheme`, `prefers-reduced-motion` and `prefers-contrast: more` follow the settings |
| [inputs-text-scale-sets-root-font-size](inputs-text-scale-sets-root-font-size.kav) | inputs | positive | `text_scale: 1.5` makes the root font 24px, so `2rem` is 48px |
| n/a | defaults | | `Prefs()` as the test app's default is in [testing/test-app](../../testing/test-app/README.md) |
