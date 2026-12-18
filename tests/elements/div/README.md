# roop.div

`div(children: [Node] = [], …)` is a block with no meaning of its own, as HTML's `<div>`: it groups other nodes for layout and styles. It takes the attributes every element takes ([API 1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes)) and every handler ([5.1](../../../docs/api/05-events-and-input.md#51-handlers)). Its role is generic, so the accessibility tree leaves it out ([8.1](../../../docs/api/08-accessibility.md#81-roles)). It is the element most cases use as a wrapper, so the inputs, places and edges of children are written here.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-card](basic-card.kav) | basic | positive | a div holding two paragraphs |
| n/a | forms | | one form, the call; the tag form is made by the tool ([format.md](../../format.md#forms-of-the-same-case)) |
| [defaults.matrix.toml](../defaults.matrix.toml) | defaults | web, matrix | display, box and role, from the web oracle |
| [attrs-global.matrix.toml](../attrs-global.matrix.toml) | attrs | positive, matrix | every attribute of 1.3 in the tree dump |
| [attrs-hidden.matrix.toml](../attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden` takes no space and leaves the a11y tree |
| [layout-blocks.cases.toml](../layout-blocks.cases.toml) | layout | positive, row `div` | two divs stack |
| [events-click.cases.toml](../events-click.cases.toml) | events | positive, row `div` | `on_click` |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive, row `div` | generic, left out; its text shows in its place |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 9 rows | children from a literal, a const, `map`, `push`, `+`, a component, `if` and `for` in a literal, the default |
| n/a | types | | `children` is always `[Node]`; other types are misuse |
| n/a | nest | | every case nests elements; [recipes-order-summary](recipes-order-summary.kav) nests three deep |
| [places.cases.toml](places.cases.toml) | places | positive, 5 rows | a module constant, a `match` arm, an `if`, a record field, `==` |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 9 rows | no children, empty and blank text, white space, Unicode, wrapping |
| [misuse-onclick](misuse-onclick.kav) | misuse | negative | `onclick` instead of `on_click` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, row `div` | a `String` in `children` |
| [recipes-order-summary](recipes-order-summary.kav) | recipes | positive | an order summary from data |
| n/a | stages | | a tree is built while running; a tree kept in a module constant is in places |
