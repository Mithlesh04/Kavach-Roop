# roop.fragment

`fragment(children: [Node] = [])` groups nodes with no element of its own, as React's `<>…</>`: its children take its place in the parent ([API 1.4](../../../docs/api/01-elements.md#14-children)). It has no box, no role and no style. Whether it takes the attributes of 1.3 (`id`, `hidden`, …) is not in the API, so no case gives it any. Components that give a fragment are the [components group's](../../components/fragment-and-nothing/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-no-box](basic-no-box.kav) | basic | positive | no layout line; its children stack as siblings |
| n/a | forms | | one form, the call |
| n/a | defaults, layout | | it has no box: basic shows that |
| n/a | attrs | | not in the API (above) |
| n/a | events | | it has no box to click and no handlers |
| [a11y-fragment-adds-nothing](../../components/fragment-and-nothing/a11y-fragment-adds-nothing.kav) | a11y | positive | no accessibility node, in the components group |
| [nest-fragments](../../components/fragment-and-nothing/nest-fragments.kav) | nest | positive | fragments in fragments flatten, in the components group |
| [misuse.cases.toml](../../components/fragment-and-nothing/misuse.cases.toml) | misuse | negative | in the components group |
| [basic-fragment-rows](../../components/fragment-and-nothing/basic-fragment-rows.kav) | recipes | positive | a component giving two rows, in the components group |
| n/a | stages | | nothing differs between stages |
