# Components that give a fragment or nothing

A component gives one `Node`. To give several, it gives `fragment(children: [...])`, whose children take its place in the parent, as React's `<>…</>`. To show nothing, it gives `nothing()`, which is `fragment(children: [])` ([API 1.4](../../../docs/api/01-elements.md#14-children)). Neither adds a box or an accessibility node.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-fragment-rows](basic-fragment-rows.kav) | basic | positive | two rows from a fragment, then the parent's own row, laid out in one column |
| [nest-fragments](nest-fragments.kav) | nest | positive | a fragment in a fragment, with a `nothing()` inside, flattens |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 4 rows | a badge that gives `nothing()` for 0 and below |
| [a11y-fragment-adds-nothing](a11y-fragment-adds-nothing.kav) | a11y | positive | no node for the fragment or for `nothing()` |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 3 rows | a list, `none`, `nothing()` with children |
| n/a | forms | | one form each: `fragment(children:)` and `nothing()` |
| n/a | layout | | made by the tool from the other cases |
| n/a | inputs | | a fragment's children are any Nodes, as in [../children-prop/](../children-prop/README.md) |
| n/a | fails | | nothing here fails while running |
| n/a | recipes | | the badge of edges is the usual recipe |
| n/a | stages | | the same at every stage |
