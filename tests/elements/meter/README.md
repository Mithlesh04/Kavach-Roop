# roop.meter

`meter(value: Float, …)` shows a level within a known range (stock left, disk used), as HTML's `<meter>`: an inline-block gauge, the `meter` role. `meter(value: Float, min: Float = 0.0, max: Float = 1.0, low: Float? = none, high: Float? = none, optimum: Float? = none)`, as HTML's; `value` has no default. Other attributes: those of [API 1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-stock-level](basic-stock-level.kav) | basic | positive | a labelled meter in the tree dump |
| n/a | forms | | one form, the call |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | defaults | web, row `meter` | display, box and role, from the web oracle |
| n/a | attrs | | the shared attribute matrices leave meter out, as its `value` has no default |
| n/a | attrs, edges | | `min`, `max`, `low`, `high`, `optimum` and values past them: not written yet |
| n/a | layout | | its size is the browser's: the oracle checks it in defaults-controls |
| n/a | events | | it takes the handlers every element takes and does nothing of its own |
| [defaults-controls.cases.toml](../defaults-controls.cases.toml) | a11y | web | `meter` and how its value is written, from the oracle |
| n/a | inputs, places | | as every element: [div](../div/README.md) |
| [misuse-percent-text](../progress/misuse-percent-text.kav) | misuse | negative | text as a value: the same mistake, in the progress folder |
| n/a | recipes | | not written yet |
| n/a | stages | | nothing differs between stages |
