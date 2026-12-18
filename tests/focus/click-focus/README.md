# roop.behaviour.click-focus

A click on a focusable element focuses it, including one with `tab_index: -1`, as on the web: -1 only keeps an element out of the Tab order. A click elsewhere leaves focus where it was, unless it lands on another focusable element ([API 5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard)).

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-what-a-click-focuses.cases.toml](inputs-what-a-click-focuses.cases.toml) | inputs | positive, 9 rows | buttons, fields, `tab_index` 0 and -1, text inside a button; plain text and disabled controls keep focus |
