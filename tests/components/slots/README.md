# Named slots

A slot is a named parameter of type `Node`: `title: Node`, `actions: Node = nothing()`. A component has as many as it needs; there is no single special list ([API 1.5](../../../docs/api/01-elements.md#15-components)). A slot that may be left out defaults to `nothing()` ([API 1.4](../../../docs/api/01-elements.md#14-children)). For a list of nodes, see [children](../children-prop/README.md).

Slots are not named `header` or `footer` here: a parameter with an element's name would hide that element's function inside the component.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-panel-slots](basic-panel-slots.kav) | basic | positive | title, body and actions slots; each keeps its role |
| n/a | forms | | by name and by position are rows of inputs |
| n/a | layout | | made by the tool from the other cases |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 6 rows | left out, `nothing()`, a text node, by position, a fragment, named in another order |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 5 rows | a missing slot, a String, a list, an unknown slot, `none` |
| n/a | types | | a slot is always a `Node` |
| n/a | edges | | an empty slot is the `nothing()` row of inputs |
| n/a | fails | | slots are checked while compiling |
| n/a | recipes | | [../composition/](../composition/README.md) |
| n/a | stages | | the same at every stage |
