# roop.behaviour.composition

While an input method composes text, the field shows the composition and `on_input` isn't called. When the composition is committed, `on_input` is called once with the whole new text; when it is cancelled, the field shows what it had before ([API 5.6](../../../docs/api/05-events-and-input.md#56-composed-text-ime)). `Do.Compose`, `Do.Commit` and `Do.CancelCompose` play it ([API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do)). That `on_input` isn't called while composing is also in [events/on-input](../../events/on-input/README.md). What `app.a11y()` shows as the value during a composition is not in the API yet.

| Case | Category | Check | About |
|---|---|---|---|
| [script.cases.toml](script.cases.toml) | script | positive, 6 rows | commit, cancel, two commits, typing after, a composition over a selection |
