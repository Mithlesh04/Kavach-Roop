# roop.behaviour.stop-and-prevent

`e.stop()` keeps an event from the elements further out; `e.prevent()` keeps the element from doing what it does by itself ([API 5.2](../../../docs/api/05-events-and-input.md#52-the-order-events-go-in)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-block-a-key](basic-block-a-key.kav) | basic | positive | `prevent()` for digits keeps them out of a name field |
| [values-a-click](values-a-click.kav) | values | positive | what a `Click` says, by pointer and by key |
| [events-child-and-parent.matrix.toml](events-child-and-parent.matrix.toml) | events | positive, 75 combinations | no handler, goes on, stops, prevents or both, on the child and on the parent × a letter, Enter and Tab |
| [mix-checkbox-in-a-row](mix-checkbox-in-a-row.kav) | mix | positive | a stopped click still ticks; a prevented one still reaches the row |
| [recipes-delete-inside-a-card](recipes-delete-inside-a-card.kav) | recipes | positive | a button inside something clickable |
| [recipes-form-not-sent](recipes-form-not-sent.kav) | recipes | positive | a prevented Submit |
| [misuse-bool-instead](misuse-bool-instead.kav) | misuse | negative | a handler that gives `true` |
