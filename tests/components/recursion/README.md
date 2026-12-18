# Recursive components

A component may call itself, as any Kavach function may (Kavach spec 3.8). A tree view walks a union whose variant holds a list of the union, `type Entry = File(name: String) | Folder(name: String, items: [Entry])` (Kavach spec 2.6). A stateless view may give itself to `map`; one that keeps state is a hook and calls itself in a `for` loop with a key per child ([API 4.2](../../../docs/api/04-state-and-hooks.md#42-hooks), [4.6](../../../docs/api/04-state-and-hooks.md#46-lists-and-keys)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-file-tree](basic-file-tree.kav) | basic | positive | three levels, each indented 16 px, as a layout dump |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 4 rows | one file, an empty folder, a flat folder, four levels |
| [misuse-stateful-in-map](misuse-stateful-in-map.kav) | misuse | negative | a stateful view given to `map` for its children |
| [recipes-collapsible-tree](recipes-collapsible-tree.kav) | recipes | positive | folders that close on a click, keyed by position |
| n/a | forms | | `map` and keyed `for` are the two forms, each shown above |
| n/a | layout | | made by the tool from the other cases |
| n/a | fails | | a tree deep enough to run out of stack panics as Kavach spec 3.8 says; that is the language's case, not the framework's |
| n/a | stages | | the same at every stage |
