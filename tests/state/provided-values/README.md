# roop.behaviour.provided-values

Kavach's `provide Name = value { … }` (Kavach spec [3.12](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/03-functions.md#312-provided-values)) is React's context: a component reads the innermost provided value with `Name.current()`, a `Name?`, and nothing is passed down between. An inner `provide` of the same type hides the outer one inside its block. API [4.8](../../../docs/api/04-state-and-hooks.md#48-provided-values).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-read-in-a-deep-component](basic-read-in-a-deep-component.kav) | basic | positive | a label two calls down reads the theme |
| [nest-inner-hides-outer](nest-inner-hides-outer.kav) | nest | positive | an inner `provide` for a footer only |
| [edges-nothing-provided](edges-nothing-provided.kav) | edges | positive | `current()` is `none`, the default is used |
| [mix-a-value-from-state](mix-a-value-from-state.kav) | mix | positive | the provided value follows a state |
| [render/wait: places-provide-around-the-loop](../../render/wait/places-provide-around-the-loop.kav) | places | positive | the whole loop inside `provide` |
| n/a | misuse | | providing a built-in type is Kavach's own rule (3.12), covered by Kavach's tests |

Left out: what a handler's lambda reads. Kavach 3.12 says a lambda reads the value provided where it is called; the API doesn't say whether the framework calls handlers inside the `provide` blocks that were open when they were made.
