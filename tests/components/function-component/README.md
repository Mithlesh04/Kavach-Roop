# A component is a function

A component is a plain Kavach function that gives a `Node`. Its parameters are its props, passed by name or by position, with defaults as any function's ([API 1.5](../../../docs/api/01-elements.md#15-components), Kavach spec 3.2). Making a `Node` draws nothing; `app.show` draws it.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-price-tag](basic-price-tag.kav) | basic | positive | a component with one default prop |
| n/a | forms | | one form today, the call; the tag form (API 1.6) is made from every case mechanically |
| n/a | layout | | made by the tool from the other cases |
| [inputs.cases.toml](inputs.cases.toml) | inputs | positive, 6 rows | literal, expression, call result, named out of order, positional, negative |
| n/a | types | | the types of props are in [../props/](../props/README.md) |
| n/a | nest | | components inside components are in [../composition/](../composition/README.md) |
| [places.cases.toml](places.cases.toml) | places | positive, 5 rows | in a const, an if expression, a list literal, a lambda, as a function value |
| [places-module-constant](places-module-constant.kav) | places | positive | a Node kept as a module constant |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 6 rows | ends with a String, shows a String, unknown, missing and extra props, wrong type |
| n/a | fails | | a stateless component has nothing that fails while running; duplicate ids are in [../lists/](../lists/README.md) |
| [recipes-order-summary](recipes-order-summary.kav) | recipes | positive | an order summary from one record, read as an accessibility tree |
| n/a | edges | | edge values of props are in [../props/](../props/README.md) |
| n/a | stages | | a component is an ordinary function: nothing differs between check, run and build |
