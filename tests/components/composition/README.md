# Components inside components

Components call other components: a page is a function that calls a header, a list and a footer, each a function too ([API 1.5](../../../docs/api/01-elements.md#15-components)). A parent that calls a stateful child is a hook itself, and each call place keeps its own state ([API 4.2](../../../docs/api/04-state-and-hooks.md#42-hooks), Kavach spec 3.11). A value many levels need is provided, not passed down ([API 4.8](../../../docs/api/04-state-and-hooks.md#48-provided-values)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-page-of-parts](basic-page-of-parts.kav) | basic | positive | a page of a header bar and a cart of lines |
| [script-separate-state](script-separate-state.kav) | script | positive | two counters in one parent keep two counts |
| [mix-theme-provided](mix-theme-provided.kav) | mix | positive | a deep component reads a provided `Theme` |
| [misuse-stateful-under-if](misuse-stateful-under-if.kav) | misuse | negative | a stateful child under `if` without a key |
| [recipes-quantity-stepper](recipes-quantity-stepper.kav) | recipes | positive | state lifted to the parent, changes reported through a function prop |
| n/a | forms | | one form, the call; tags come later (API 1.6) |
| n/a | layout | | made by the tool from the other cases |
| n/a | inputs | | what a component is given is in [../props/](../props/README.md) |
| n/a | nest | | every case here is nesting |
| n/a | edges | | deep nesting is in [../recursion/](../recursion/README.md) |
| n/a | fails | | nothing here fails while running |
| n/a | stages | | the same at every stage |
