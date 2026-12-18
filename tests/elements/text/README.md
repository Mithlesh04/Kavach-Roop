# roop.text

`text(value: String) -> Node` is a run of text, the only way to put text in a tree; its value is passed by position ([API 1.1](../../../docs/api/01-elements.md#11-an-element-is-a-function-call), [1.2](../../../docs/api/01-elements.md#12-text)). It is shown exactly as given, never read as markup, and its white space collapses as `white-space: normal` says unless a style sets another. In the accessibility tree it is a `text` node, at its nearest shown parent's level.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-greeting](basic-greeting.kav) | basic | positive | a template's values in a text, in the text and a11y dumps |
| n/a | forms | | one form, `text("…")` |
| n/a | defaults, attrs | | it has no attributes and no style of its own: it takes its parent's |
| [edges.cases.toml](../div/edges.cases.toml) | layout | positive | its line boxes in a div, in the div folder |
| n/a | events | | it takes no handlers: a click on it reaches its parent (5.2) |
| [a11y-roles.cases.toml](../a11y-roles.cases.toml) | a11y | positive | a text node in place of a generic parent |
| [inputs.cases.toml](../div/inputs.cases.toml) | inputs | positive | texts from literals, data and templates, in the div folder |
| [edges-text-not-markup.matrix.toml](../edges-text-not-markup.matrix.toml) | edges | positive, matrix | tags, entities and comments show as written, in 33 elements |
| [edges.cases.toml](../div/edges.cases.toml) | edges | positive | empty, blank, runs of spaces, Unicode, wrapping |
| [misuse-number](misuse-number.kav) | misuse | negative | an `Int` given to text |
| [misuse-named-value](misuse-named-value.kav) | misuse | negative | `text(content: …)` |
| [misuse-string-child.cases.toml](../misuse-string-child.cases.toml) | misuse | negative, 39 rows | a `String` where `text(…)` belongs |
| n/a | recipes | | every recipe in the group uses it |
| n/a | stages | | nothing differs between stages |
