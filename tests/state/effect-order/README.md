# roop.behaviour.effect-order

Effects run after the render, in tree order, children before parents, as React's do: a component's effects run after those of every component it calls. Siblings go in the order they are called. API [4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-children-before-parents](basic-children-before-parents.kav) | basic | positive | header, rows, list, page |
| [edges-only-changed-inputs-run](edges-only-changed-inputs-run.kav) | edges | positive | a later render runs only the effects whose inputs changed, in the same order |
| [use-effect: nest-a-custom-hook](../../hooks/use-effect/nest-a-custom-hook.kav) | nest | positive | two effects of one component, in the order called |
| n/a | misuse, fails | | the order is never wrong code |
