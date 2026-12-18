# roop.nothing

`nothing()` is a node that shows nothing: `fragment(children: [])` ([API 1.4](../../../docs/api/01-elements.md#14-children)). It is what a branch gives when it has nothing to show, since a function that gives a `Node` must give one. It has no box, no role and no attributes. Components that give it are the [components group's](../../components/fragment-and-nothing/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-left-out](basic-left-out.kav) | basic | positive | an `if` branch that shows nothing |
| n/a | forms | | one form, the call |
| n/a | defaults, layout, attrs | | it has no box and takes no arguments: basic shows it takes no space |
| n/a | events | | nothing to click |
| [a11y-fragment-adds-nothing](../../components/fragment-and-nothing/a11y-fragment-adds-nothing.kav) | a11y | positive | no accessibility node, in the components group |
| [edges.cases.toml](../../components/fragment-and-nothing/edges.cases.toml) | edges | positive | a badge that gives `nothing()` for 0, in the components group |
| [misuse.cases.toml](../../components/fragment-and-nothing/misuse.cases.toml) | misuse | negative | `nothing()` with children, `none` for a node, in the components group |
| [edges.cases.toml](../../components/fragment-and-nothing/edges.cases.toml) | recipes | positive | the badge is the usual recipe |
| n/a | stages | | nothing differs between stages |
