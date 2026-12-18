# roop.behaviour.flex-overflow

Flex items that can't shrink (`flex-shrink: 0`, or their automatic minimum size) run past the container's end. The container's own size doesn't change, `overflow` decides only what is clipped and scrolled, and `safe` alignment keeps overflowing items from going past the start edge ([CSS Flexbox 1 section 4.5](https://www.w3.org/TR/css-flexbox-1/#min-size-auto), CSS Box Alignment 3 section 4.4; [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). Scrolling is in [layout-overflow](../../layout-overflow/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-no-shrink-overflows](basic-no-shrink-overflows.kav) | basic | positive | two 150px cards in a 200px row |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | direction × wrap × overflow × justify (safe and unsafe) × how items fit, pairwise |
| n/a | misuse | | overflow has no wrong form of its own |
