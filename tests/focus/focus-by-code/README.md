# roop.focus

`roop.focus(id: String) -> Bool` moves focus by code, from a handler or an effect. An `id` no element has, or an element that can't take focus (a `p` with an id), does nothing and gives `false` ([API 5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard)). It takes an id, not a selector.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-focus-from-a-handler](basic-focus-from-a-handler.kav) | basic | positive | a button moves focus to a field |
| [edges-ids.cases.toml](edges-ids.cases.toml) | edges | positive, 7 rows | a known id, `tab_index: -1`, an element that can't take focus, a typo, a selector, `""`, case |
| [recipes-focus-on-open](recipes-focus-on-open.kav) | recipes | positive | focus the search field from an effect |
