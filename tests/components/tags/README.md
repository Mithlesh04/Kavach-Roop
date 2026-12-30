# roop.behaviour.tags

Components and elements written as tags, `<card title="Cart">…</card>`, which Kavach 1.1.0 compiles as the calls they stand for (Kavach spec 1.16, [API 1.6](../../../docs/api/01-elements.md#16-the-html-shaped-form)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-a-component-as-a-tag](basic-a-component-as-a-tag.kav) | basic | positive | a component's tag, its content in `children`, with state and a click |
| [values-text-and-holes](values-text-and-holes.kav) | values | positive | text with holes is one text node; a list of nodes in a hole |
| [misuse-capitalised-name](misuse-capitalised-name.kav) | misuse | negative | `<Card>` is an error that offers `card` |
