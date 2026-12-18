# roop.behaviour.z-index

`z-index` orders positioned boxes when they overlap: higher is on top, equal levels (and `auto` with `0`) keep tree order, negative values go below, and a positioned box with a `z-index` other than `auto` makes a stacking context that keeps its children's values inside it (CSS 2 Appendix E, section 9.9; [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)).

`app.layout()` lists boxes in tree order and shows no stacking ([API 9.3](../../../docs/api/09-testing.md#93-dumps)). So these cases see what is on top the way a person does: a click lands at the centre of the target's box and reaches the topmost element there ([API 9.2, 5.2](../../../docs/api/09-testing.md#92-scripted-events-do)), whose handler writes its name.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-dump-keeps-tree-order](basic-dump-keeps-tree-order.kav) | basic | positive | the dump doesn't change with z-index |
| [basic-stacking-context-holds-its-children](basic-stacking-context-holds-its-children.kav) | basic | positive | z-index 100 inside a z-index 1 card loses to 2 |
| [layout-stacking.cases.toml](layout-stacking.cases.toml) | layout | positive, 8 rows | higher, equal, auto, 0 and negative z-index, by who gets the click |
| n/a | misuse | | bad values are in `styles/z-index/` |
