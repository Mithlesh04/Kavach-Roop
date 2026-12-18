# roop.input (checkbox)

`input(kind: InputKind.Checkbox)` takes `checked: Bool` and `indeterminate: Bool = false`, and calls `on_change: fn(roop.Change)`, whose `checked` is the new state ([API 5.3](../../../docs/api/05-events-and-input.md#53-form-controls)). It is controlled: it shows the `checked` it was given at the last render. A box with `indeterminate: true` is shown as partly checked, state `mixed` in [a11y/states](../../a11y/states/README.md). Which events toggle it is in [events/on-change](../../events/on-change/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-agree](basic-agree.kav) | basic | positive | a click checks it and focuses it |
| [edges-not-given-back](edges-not-given-back.kav) | edges | positive | held at `false`, every click asks for `true` |
| [edges-label-click](edges-label-click.kav) | edges | positive | a click on its `label(for_id:)` toggles it |
| [edges-indeterminate-click](edges-indeterminate-click.kav) | edges | positive | a click on a partly checked box asks for `true` |
