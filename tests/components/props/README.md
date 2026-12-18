# Props as parameters

A component's props are its parameters: each has a type, may have a default, and is passed by position or by name ([API 1.5](../../../docs/api/01-elements.md#15-components), Kavach spec 3.2). There is no catch-all for unknown props: a prop the function doesn't declare is an `arguments` error, as for any call.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-user-card](basic-user-card.kav) | basic | positive | one call takes the default, one gives the prop |
| n/a | forms | | a prop is a parameter; its two call forms (by position, by name) are rows of inputs |
| n/a | layout | | made by the tool from the other cases |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 5 rows | only the required prop, one or all defaults given, by name and by position |
| [types-optional-prop](types-optional-prop.kav) | types | positive | `String? = none`, read with `if let` |
| [types-union-prop](types-union-prop.kav) | types | positive | a union prop with a variant as its default |
| [types-function-prop](types-function-prop.kav) | types | positive | a `fn()` prop handed to `on_click` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 6 rows | Hindi, markup-like text, an entity, zero and negative numbers, a quote |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 5 rows | unknown, missing, wrong types both ways, `none` for a `String` |
| n/a | nest | | props that are Nodes are in [../slots/](../slots/README.md) and [../children-prop/](../children-prop/README.md) |
| n/a | places | | where a component is called is in [../function-component/](../function-component/README.md) |
| n/a | fails | | props are checked while compiling; nothing about them fails while running |
| n/a | recipes | | the recipes of the other folders pass props |
| n/a | stages | | props are ordinary parameters: the same at every stage |
