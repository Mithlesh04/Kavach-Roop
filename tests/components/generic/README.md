# Generic components

A component may have type parameters, as any Kavach function may (Kavach spec 2.9): `fn item_list<T>(items: [T], shown: fn(T) -> String) -> Node`. A type parameter with no bound can only be printed or put in a text template; anything more is asked of the caller through a function prop ([API 1.5](../../../docs/api/01-elements.md#15-components)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-item-list](basic-item-list.kav) | basic | positive | one generic list shows numbers and records |
| [types.cases.toml](types.cases.toml) | types | positive, 5 rows | Ints, Strings, Floats, Bools and optionals put in a template |
| [misuse-method-on-t](misuse-method-on-t.kav) | misuse | negative | a method called on an unbound `T` |
| n/a | forms | | type arguments are worked out from the call; writing them is Kavach's rule, not the framework's |
| n/a | layout | | made by the tool from the other cases |
| n/a | edges | | an empty list is in [../lists/](../lists/README.md) |
| n/a | fails | | nothing here fails while running |
| n/a | recipes | | the basic case is the usual recipe |
| n/a | stages | | a generic function is compiled once per type, the same at every stage |
