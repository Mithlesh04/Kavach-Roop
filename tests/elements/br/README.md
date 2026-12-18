# roop.br

`br(…)` is a line break, as HTML's `<br>` ([API 1.2](../../../docs/api/01-elements.md#12-text)). It is a void element: it has no `children` parameter. It takes the attributes of [1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes), though few mean anything on a break.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-two-lines](basic-two-lines.kav) | basic | positive | two lines of an address |
| n/a | forms | | one form, the call |
| n/a | defaults | | it has no box of its own; what a browser shows for it in a layout or accessibility dump is the web oracle's, once a case needs it |
| [attrs-void.cases.toml](../attrs-void.cases.toml) | attrs | positive, 3 rows | id, `hidden`, title in the tree dump |
| [edges.cases.toml](edges.cases.toml) | layout, edges | positive, 3 rows | between texts, after a space, several |
| n/a | events | | it has no box a pointer can land on |
| n/a | a11y | | browsers differ in exposing a break as a node: left to the oracle |
| n/a | inputs, places | | it takes no values |
| [misuse-void-children.cases.toml](../misuse-void-children.cases.toml) | misuse | negative, row `br` | children on a br |
| [recipes-address-lines](recipes-address-lines.kav) | recipes | positive | an address from a list of lines |
| n/a | stages | | nothing differs between stages |
