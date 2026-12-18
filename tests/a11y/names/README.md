# roop.behaviour.names

An element's name is worked out as the W3C's Accessible Name and Description Computation says, in this order: `label`; for a control, the text of the `label(for_id:)` whose `for_id` is its `id`; `alt` for an image; the element's own text for roles named by their content (buttons, links, headings); then `title` ([API 8.2](../../../docs/api/08-accessibility.md#82-names)). AccName and HTML-AAM decide where they differ from the API's list: a list item takes a name from the author only (`label`), so its text is a child, not its name; a link's or heading's text stays its child, while a button's doesn't (its children are presentational). The cases take each pair of sources, so the table shows which one wins. The `label` element itself is generic, so its text stands alone in the tree.

| Case | Category | Check | About |
|---|---|---|---|
| [a11y-name-order.cases.toml](a11y-name-order.cases.toml) | a11y | positive, 20 rows | label, label element, content and title on buttons, links, headings, list items and controls |
| [a11y-images.cases.toml](a11y-images.cases.toml) | a11y | positive, 5 rows | alt, label and title on images; a link named by its image; `alt: ""` |
