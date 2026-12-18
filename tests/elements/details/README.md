# roop.details

`details(open: Bool = false, on_toggle: fn(Bool), children: [Node] = [], …)` is a part that opens and closes, as HTML's `<details>`: its first `summary` child is always shown, the rest only when it is open. It is controlled: a click on its summary, or Enter or Space on it, calls `on_toggle(!open)`, and it opens only when the program gives `open: true` back. Its summary has the state `expanded` from `open`. Attributes: those of [API 1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-faq](basic-faq.kav) | basic | positive | a summary and an answer, in the tree dump |
| n/a | forms | | one form, the call |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | with no summary, closed: the web's box and role |
| [attrs-open.cases.toml](attrs-open.cases.toml) | attrs | web, 3 rows | closed, open, `open: false` |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` |
| n/a | layout | | checked by the oracle in defaults and attrs-open |
| [events-toggle.cases.toml](events-toggle.cases.toml) | events | positive, 7 rows | a click, Enter and Space on the summary; open given back or not; a click on the answer |
| [attrs-open.cases.toml](attrs-open.cases.toml) | a11y | web | `expanded` on the summary |
| n/a | inputs, places, edges | | as every container: [div](../div/README.md) |
| [misuse-open-text](misuse-open-text.kav) | misuse | negative | `open: "open"` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `details` | a `String` in `children` |
| [recipes-faq](recipes-faq.kav) | recipes | positive | an FAQ from data, each question keeping its own open state |
| n/a | stages | | nothing differs between stages |
