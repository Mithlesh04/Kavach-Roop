# Children of a component

A component takes children the way it takes any prop: a parameter `children: [Node] = []`. There is no special list; the component decides where they go ([API 1.4](../../../docs/api/01-elements.md#14-children), [1.5](../../../docs/api/01-elements.md#15-components)). Named places for nodes are [slots](../slots/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-card-children](basic-card-children.kav) | basic | positive | a card puts two paragraphs after its heading |
| n/a | forms | | by name and by position are rows of inputs |
| n/a | layout | | made by the tool from the other cases |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 8 rows | left out, empty, one, by position, mapped, a fragment, `nothing()`, another card |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 4 rows | a String, a String among Nodes, one Node not in a list, a list of Strings |
| n/a | types | | children is always `[Node]` |
| n/a | edges | | empty and one child are rows of inputs |
| n/a | fails | | nothing about children fails while running |
| n/a | recipes | | [../composition/](../composition/README.md) and [../slots/](../slots/README.md) use children in recipes |
| n/a | stages | | the same at every stage |
