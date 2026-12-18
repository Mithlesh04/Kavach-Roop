# css.at.media

`@media` takes `prefers-color-scheme`, `prefers-reduced-motion`, `prefers-contrast`, `min-width`, `max-width`, `min-height`, `max-height` and `and` ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). The widths and heights are the window's; the preferences are the system's settings ([6.6](../../../docs/api/06-app-and-desktop.md#66-system-settings)), which a test changes with `Do.Prefs` and a size with `Do.Resize` ([9.2](../../../docs/api/09-testing.md#92-scripted-events-do)). Each change renders again ([4.1](../../../docs/api/04-state-and-hooks.md#41-the-render-loop)), so the cases print once per render.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-dark-accent](basic-dark-accent.kav) | basic | positive | the API's own example: a dark `--accent` under `prefers-color-scheme: dark` |
| [values-size.cases.toml](values-size.cases.toml) | values | positive, 8 rows | each width and height feature, at its edge too, and `em` in a query |
| [values-prefs.cases.toml](values-prefs.cases.toml) | values | positive, 6 rows | each preference feature, both ways |
| [mix-width-and-dark](mix-width-and-dark.kav) | mix | positive | `and` matches only when both hold |
| [mix-media-turns-it-off](../keyframes/mix-media-turns-it-off.kav) | mix | positive | `prefers-reduced-motion` stops an animation |
