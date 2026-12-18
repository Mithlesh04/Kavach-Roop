# roop.behaviour.nested-flex

A flex item may itself be a flex container. Its outer size comes from the outer container's rules, and its items are laid out inside that size, as [CSS Flexbox 1](https://www.w3.org/TR/css-flexbox-1/) says for each level ([API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). An app shell, a sidebar beside a header and a body, is the usual case.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-sidebar-and-main](basic-sidebar-and-main.kav) | basic | positive | a row with a sidebar, and a column inside the rest |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | outer × inner direction × the inner one's `flex` × `align-items`, pairwise |
| n/a | misuse | | nesting has no wrong form of its own |
