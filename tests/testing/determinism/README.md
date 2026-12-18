# Determinism

A test app gives the same dumps on every system and in both engines: the font is Ahem, the clock is frozen, the scale is 1.0 unless the script changes it, tasks run in a fixed order, and the system settings are `Prefs()` unless given ([API 9.4](../../../docs/api/09-testing.md#94-determinism)). Layout is in CSS pixels, so the screen's scale changes no dump ([API 3.5](../../../docs/api/03-layout-and-text.md#35-pixels-and-scale)).

| Case | Category | Check | About |
|---|---|---|---|
| [stages-same-every-run.matrix.toml](stages-same-every-run.matrix.toml) | stages | positive, 9 combinations × 2 engines × 5 runs | layout, accessibility tree and render count for 0, 1 and 3 clicks at scales 1, 1.5 and 2 |
