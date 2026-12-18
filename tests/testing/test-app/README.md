# roop.test_app

`test_app(title = "Test", width = 400, height = 300, events = [], styles = [], fonts = [], prefs = Prefs(), scale = 1.0, finish_tasks = true, on_link = none) -> App` gives an `App` with no window, no GPU and no capability, a frozen clock, the Ahem font and scripted events ([API 9.1](../../../docs/api/09-testing.md#91-the-test-app)). The program's own loop runs on it.

| Case | Category | Check | About |
|---|---|---|---|
| [defaults-title](defaults-title.kav) | defaults | positive | titled "Test" |
| [defaults-size](defaults-size.kav) | defaults | positive | 400 × 300 |
| [defaults-prefs](defaults-prefs.kav) | defaults | positive | `Prefs()`: light, no high contrast, motion allowed, text scale 1.0 |
| [inputs-title-and-size.cases.toml](inputs-title-and-size.cases.toml) | inputs | positive, 4 rows | other titles and sizes |
| [wait: script-finish-tasks-by-hand](../wait/script-finish-tasks-by-hand.cases.toml) | script | positive, 3 rows | `finish_tasks: false`; linked, not copied |
| [security/capabilities: basic-test-app-needs-none](../../security/capabilities/basic-test-app-needs-none.kav) | basic | positive | needs no capability; linked, not copied |
| n/a | defaults | | `scale: 1.0` changes nothing a dump shows: layout is in CSS pixels at every scale ([determinism](../determinism/README.md) runs scales 1, 1.5 and 2) |
