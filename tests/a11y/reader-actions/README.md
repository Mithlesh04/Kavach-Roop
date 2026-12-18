# roop.Do.Reader

`Do.Reader(target: target, action: roop.ReaderAction)` plays an action a screen reader may take on an element ([API 8.4](../../../docs/api/08-accessibility.md#84-states-and-actions), [API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do)): `Click` calls what a click calls, `Focus` moves focus, `SetValue(value: String)` sets a field's value as typing it would, `ScrollIntoView` scrolls the element into view, and `Increment` and `Decrement` step a range. Whether `Click` and `SetValue` also move focus, and how many `on_input` calls `SetValue` makes, are not in the API yet, so no case reads them.

| Case | Category | Check | About |
|---|---|---|---|
| [a11y-actions.cases.toml](a11y-actions.cases.toml) | a11y | positive, 5 rows | click, focus, set a value, increment and decrement |
| [a11y-scroll-into-view](a11y-scroll-into-view.kav) | a11y | positive | a button far below comes into view |
