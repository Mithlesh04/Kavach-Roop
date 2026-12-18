# roop.behaviour.disabled

A click on a `disabled` control reaches no handler, its own or its parents', as on the web ([API 5.2](../../../docs/api/05-events-and-input.md#52-the-order-events-go-in)). That a disabled control is left out of the Tab order is in [focus/tab-order](../../focus/tab-order/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-disabled-button](basic-disabled-button.kav) | basic | positive | neither the button's handler nor its parent's runs |
| [events-controls.matrix.toml](events-controls.matrix.toml) | events | positive, 10 combinations | five controls, enabled and disabled |
