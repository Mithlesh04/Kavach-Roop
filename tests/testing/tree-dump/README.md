# roop.App.tree

`app.tree() -> String` writes the element tree as given to `show` (not `body`), one line per node, indented as `layout`: the tag, `#id`, `.class`es, then each attribute that isn't its default as `name=value`, the global ones of API 1.3 first in their order, then the element's own in the catalog's order. Texts are in double quotes with `"` and `\` written `\"` and `\\`, a `Bool` is its bare name when `true`, a union value is its variant's name, a `Style` is `style`, and a handler is its name alone ([API 9.3](../../../docs/api/09-testing.md#93-dumps)).

| Case | Category | Check | About |
|---|---|---|---|
| [inputs-attributes.cases.toml](inputs-attributes.cases.toml) | inputs | positive, 11 rows | text, id and classes, `Bool`s, `String`s, defaults left out, `hidden`, a handler, nesting |
| [inputs-unions-roles-and-escapes](inputs-unions-roles-and-escapes.kav) | inputs | positive | `kind=Checkbox`, `role=Alert`, `style`, an `Int`, the order of global attributes, escaped quotes and backslashes |
| n/a | inputs | | `fragment` and `nothing` in the tree: whether they have lines of their own is not in the API |
