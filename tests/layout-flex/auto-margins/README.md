# roop.behaviour.flex-auto-margins

In a flex container, `auto` margins take free space before `justify-content` and `align-self` do: on the main axis they push items apart, and on the cross axis an item with two auto margins is centred ([CSS Flexbox 1 section 8.1](https://www.w3.org/TR/css-flexbox-1/#auto-margins); [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported)). Unlike block flow ([layout-block/auto-margins](../../layout-block/auto-margins/README.md)), auto top and bottom margins work here.

| Case | Category | Check | About |
|---|---|---|---|
| [layout.cases.toml](layout.cases.toml) | layout | positive, 6 rows | push apart, centre both ways, to the bottom, against `justify-content` |
| n/a | basic | | the first row of the table is the simplest use |
| n/a | misuse | | `auto` is a valid margin everywhere |
