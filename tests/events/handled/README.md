# roop.Handled

`on_key` gives `roop.Handled.Yes` to stop the key there, or `roop.Handled.No` to let it go on to the parent. A key's default action (typing into a field, Tab moving focus, Enter activating a button) happens only when no handler gave `Yes` ([API 5.2](../../../docs/api/05-events-and-input.md#52-the-order-events-go-in)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-block-a-key](basic-block-a-key.kav) | basic | positive | `Yes` for digits keeps them out of a name field |
| [events-child-and-parent.matrix.toml](events-child-and-parent.matrix.toml) | events | positive, 27 combinations | nothing, `No` or `Yes` on the child and on the parent × a letter, Enter and Tab |
| [misuse-bool-instead](misuse-bool-instead.kav) | misuse | negative | `true` is not a `Handled` |
