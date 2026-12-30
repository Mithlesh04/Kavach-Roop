# components

Components are plain Kavach functions that give a `roop.Node`: props are parameters (one record with `with` when there are many), children and slots are more parameters, and a component that keeps state is a hook ([API 1.5](../../docs/api/01-elements.md#15-components), [4.2](../../docs/api/04-state-and-hooks.md#42-hooks)). Each folder is one behaviour, with the item ID `roop.behaviour.<name>`. The elements themselves are in [../elements/](../elements/); hooks, keys and state on their own are in the `hooks/` and `state/` groups.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [function-component/](function-component/README.md) | behaviour | 20 cases | `roop.behaviour.component`: a component is a function; inputs, places, misuse |
| [props/](props/README.md) | behaviour | 20 cases | `roop.behaviour.props`: parameters with defaults, by name and position, their types |
| [props-record/](props-record/README.md) | behaviour | 12 cases | `roop.behaviour.props-record`: one record of props, changed with `with` |
| [children-prop/](children-prop/README.md) | behaviour | 13 cases | `roop.behaviour.children-prop`: `children: [Node] = []` as a parameter |
| [slots/](slots/README.md) | behaviour | 12 cases | `roop.behaviour.slots`: named `Node` parameters, `nothing()` as a default |
| [composition/](composition/README.md) | behaviour | 5 cases | `roop.behaviour.composition`: components inside components, separate state, a provided theme |
| [fragment-and-nothing/](fragment-and-nothing/README.md) | behaviour | 10 cases | `roop.behaviour.component-fragments`: components that give a fragment or `nothing()` |
| [lists/](lists/README.md) | behaviour | 20 cases | `roop.behaviour.component-lists`: stateless in `map`, stateful in `for` with a key, `if` and `for` in list literals, duplicate ids |
| [generic/](generic/README.md) | behaviour | 7 cases | `roop.behaviour.generic-components`: components with type parameters |
| [tags/](tags/README.md) | behaviour | 3 cases | `roop.behaviour.tags`: components and elements written as tags |
| [recursion/](recursion/README.md) | behaviour | 7 cases | `roop.behaviour.recursive-components`: a tree view that calls itself |

## Choices these cases make

- Programs import `Node` by name (`use roop.{div, text, Node}`) and write `Node`, since `roop.Node` would need `use roop` as well (Kavach spec 10.2).
- `app.text()` is `innerText`: a block adds one line break around it and a `p` two, so a `p` beside another block leaves an empty line (`// expect output:` with nothing after it).
- Accessibility dumps leave out `div` and `span` with no name (API 8.1) and show a `text` child under roles whose children are not presentational (paragraph, heading), but not under a button.
