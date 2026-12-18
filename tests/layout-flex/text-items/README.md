# roop.behaviour.flex-text-items

Flex items that hold text: an item's flex basis `auto` is its max-content width (the text on one line), it shrinks no further than its min-content width (its longest word), and its text wraps inside whatever width it ends with ([CSS Flexbox 1 sections 4.5, 9.2](https://www.w3.org/TR/css-flexbox-1/#min-size-auto)). Text is measured in Ahem, 16px per character ([API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)). Inline elements such as `span` become blocks as flex items.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-two-labels-wrap](basic-two-labels-wrap.kav) | basic | positive | two labels shrink and wrap to two lines each |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | direction × width × align-items (baselines too) × `flex` × white-space × text, pairwise |
| n/a | misuse | | text in a flex item has no wrong form of its own |
