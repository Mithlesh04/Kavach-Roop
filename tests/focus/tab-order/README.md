# roop.behaviour.tab-order

Tab goes to the next element in the Tab order: controls, links with `href` and elements with `tab_index: 0`, in tree order, after the positive `tab_index` values in their order; `tab_index: -1` keeps an element out of the order, though a click or code can still focus it; Shift+Tab goes back ([API 5.4](../../../docs/api/05-events-and-input.md#54-focus-and-the-keyboard), [API 1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes)). A disabled control is left out, as on the web. Tab after the last element wraps to the first, and Shift+Tab before the first wraps to the last. A radio group as one stop is in [input/radio](../../input/radio/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-tree-order.cases.toml](inputs-tree-order.cases.toml) | inputs | positive, 10 rows | what is in the order and what is skipped, both ways, and wrapping |
| [inputs-positive-tab-index.cases.toml](inputs-positive-tab-index.cases.toml) | inputs | positive, 7 rows | positive values first, ties in tree order, wrapping |
