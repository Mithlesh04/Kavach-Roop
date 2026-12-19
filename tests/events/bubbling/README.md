# roop.behaviour.bubbling

An event goes to the deepest element under the pointer (or the focused element, for keys), then to each parent in turn, ending at the root; the way in is [on-before](../on-before/README.md)'s ([API 5.2](../../../docs/api/05-events-and-input.md#52-the-order-events-go-in)). A pointer event of a script lands on the centre of the target's border box ([API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do)), so a click on a parent whose child fills it reaches the child first. Stopping an event is in [stop-and-prevent](../stop-and-prevent/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-child-then-parent](basic-child-then-parent.kav) | basic | positive | the button's handler, then the card's |
| [events-handlers-on-levels.matrix.toml](events-handlers-on-levels.matrix.toml) | events | positive, 48 combinations | which of three levels have handlers × six kinds of inner element |
| [edges-depth.cases.toml](edges-depth.cases.toml) | edges | positive, 8 rows | one to six levels; a click on an outer level lands on the deepest |
