# Components in lists

A stateless component may be called once per item anywhere, in a lambda too: `names.map(grocery_row)`. A stateful one is a hook (Kavach spec 3.11), so it can't be called in a lambda or given to `map` as a value; it is called in a `for` loop with a key, React's `key` (a `for` inside the list literal works too, Kavach spec 2.2), and its state follows the key when the list's order changes ([API 1.4](../../../docs/api/01-elements.md#14-children), [4.6](../../../docs/api/04-state-and-hooks.md#46-lists-and-keys)). `key:` on a stateless call is refused; such rows tell siblings apart by `id` ([API 1.3](../../../docs/api/01-elements.md#13-attributes-every-element-takes)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-map-stateless](basic-map-stateless.kav) | basic | positive | `map` given a stateless component by name |
| [script-keyed-rows](script-keyed-rows.kav) | script | positive | keyed stateful rows keep their counts when the order flips |
| [edges.cases.toml](edges.cases.toml) | edges | positive, 4 rows | empty, one, three, Hindi names |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 6 rows | a stateful row in a `map` lambda, with a key too, as a function value, in `for` without a key, in a list literal's `for` or `if` without a key |
| [misuse-key-on-stateless](misuse-key-on-stateless.kav) | misuse | negative | `key:` on a stateless component |
| [fails-duplicate-ids](fails-duplicate-ids.kav) | fails | failure | two sibling rows with the same `id` panic |
| [forms-list-literal.cases.toml](forms-list-literal.cases.toml) | forms | positive, 5 rows | `if` and `for` inside the children list literal (Kavach spec 2.2) |
| [forms-keyed-rows-in-literal](forms-keyed-rows-in-literal.kav) | forms | positive | keyed stateful rows made by a list literal's `for` keep their counts when the order flips |
| n/a | layout | | made by the tool from the other cases |
| n/a | recipes | | [../recursion/](../recursion/README.md) builds a keyed tree |
| n/a | stages | | where a hook may be called is checked while compiling, the same at every stage |
