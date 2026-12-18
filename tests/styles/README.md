# styles

Every CSS property the framework takes, in its seven dimensions: `values`, `initial`, `inherit`, `bad`, `elements`, `combos` and `animate` ([format.md](../format.md#dimensions-of-a-css-property)). The rule is [API 2](../../docs/api/02-styles.md): each property behaves exactly as the CSS standards say.

Most of the corpus here is **matrices over the whole group**, at the top of this folder: their axes come from the catalog's `styles-*.toml` and `elements.toml`, so a property added to the catalog gets every dimension without a new file. Item folders hold hand-written cases only for the properties whose behaviour needs more: basic uses, a misuse with its fix, edge values, and a pairwise `combos` matrix.

## How these matrices read the catalog

- `prop = { from = "styles-*" }` gives one value per property; `{prop.name}`, `{prop.initial}`, `{prop.inherited}` are its fields.
- `val = { from = "styles-*", each = "samples" }` gives one value per sample of every property: `{val}` is the sample, as CSS text, and `{val.name}` the property it belongs to.
- `bad = { from = "styles-*", each = "bad" }` gives one value per refused value: `{bad.value}` is the text and `{bad.kind}` its kind (`css-bad-value`, `css-bad-unit`, …), so the template's error marker is `// error: literal/{bad.kind}`.
- A sample is put in a `css"…"` tag as it is, so it can't hold a `"`: the catalog writes CSS strings with `'`.
- `{elem.sample}` is put in a program that says only `use roop`, so the catalog writes it with `roop.` before each call.

## Matrices and tables of the whole group

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [values.matrix.toml](values.matrix.toml) | values | positive, matrix, web | every sample of every property in a `css` tag, read back with `app.style` |
| [values-sheet.matrix.toml](values-sheet.matrix.toml) | values | positive, matrix, web | every sample in a sheet rule for an id |
| [values-style.cases.toml](values-style.cases.toml) | values | positive, 21 rows | lengths, colours and keywords through `style(...)`, worked by hand |
| [forms-agree.cases.toml](forms-agree.cases.toml) | forms | positive, 19 rows | `css"…" == style(...)` is `true` for the same declarations, `false` otherwise |
| [min-max.cases.toml](min-max.cases.toml) | values | positive, 9 rows | `min()` and `max()` of lengths and percentages, nested |
| [initial.matrix.toml](initial.matrix.toml) | initial | positive, matrix, web | every property not set: its initial or inherited value |
| [initial-keywords.matrix.toml](initial-keywords.matrix.toml) | initial | positive, matrix, web | `initial`, `inherit` and `unset` on every sample's property, under a parent that sets the sample |
| [inherit.matrix.toml](inherit.matrix.toml) | inherit | positive, matrix, web | a parent sets each sample; the child gets it only when the property inherits |
| [bad.matrix.toml](bad.matrix.toml) | bad | negative, matrix | every refused value in a `css` tag, with its kind |
| [bad-kinds.cases.toml](bad-kinds.cases.toml) | bad | negative, 12 rows | one or more of each kind: unknown property, refused property, `!important`, bad value, refused unit, syntax |
| [elements.matrix.toml](elements.matrix.toml) | elements | positive, matrix, web | every sample on every element with a box: its layout and computed value show whether it applies |
| [animate.matrix.toml](animate.matrix.toml) | animate | positive, matrix, web | every animatable property's transition, read at 0, 100 and 200 ms |

## Item folders

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [animation/](animation/README.md) | property | 16 cases, 1 matrix | `css.animation` with `@keyframes`, fill modes, rounds, reduced motion |
| [background-color/](background-color/README.md) | property | 11 cases, 1 matrix | `css.background-color` |
| [border/](border/README.md) | property | 15 cases, 1 matrix | `css.border` and its sides |
| [border-radius/](border-radius/README.md) | property | 10 cases, 1 matrix | `css.border-radius` |
| [box-shadow/](box-shadow/README.md) | property | 13 cases, 1 matrix | `css.box-shadow` |
| [box-sizing/](box-sizing/README.md) | property | 12 cases, 1 matrix | `css.box-sizing` |
| [calc/](calc/README.md) | value function | 12 cases, 1 matrix | `css.calc` |
| [clamp/](clamp/README.md) | value function | 11 cases, 1 matrix | `css.clamp` |
| [color/](color/README.md) | property | 16 cases, 1 matrix | `css.color` |
| [cursor/](cursor/README.md) | property | 10 cases, 1 matrix | `css.cursor` |
| [display/](display/README.md) | property | 17 cases, 1 matrix | `css.display` |
| [font-family/](font-family/README.md) | property | 12 cases, 1 matrix | `css.font-family`, Unicode family names |
| [font-size/](font-size/README.md) | property | 15 cases, 1 matrix | `css.font-size`, em and rem chains |
| [font-weight/](font-weight/README.md) | property | 14 cases, 1 matrix | `css.font-weight`, `bolder` and `lighter` |
| [letter-spacing/](letter-spacing/README.md) | property | 13 cases, 1 matrix | `css.letter-spacing` |
| [line-height/](line-height/README.md) | property | 12 cases, 1 matrix | `css.line-height`, numbers against lengths |
| [opacity/](opacity/README.md) | property | 12 cases, 1 matrix | `css.opacity` |
| [outline/](outline/README.md) | property | 11 cases, 1 matrix | `css.outline` |
| [overflow/](overflow/README.md) | property | 11 cases, 1 matrix | `css.overflow` |
| [pointer-events/](pointer-events/README.md) | property | 7 cases, 1 matrix | `css.pointer-events`, where clicks land |
| [position/](position/README.md) | property | 14 cases, 1 matrix | `css.position` |
| [style/](style/README.md) | function | 10 cases | `roop.style`, `Style.merge`, its misuses |
| [text-transform/](text-transform/README.md) | property | 10 cases, 1 matrix | `css.text-transform` |
| [transform/](transform/README.md) | property | 13 cases, 1 matrix | `css.transform` |
| [transition/](transition/README.md) | property | 14 cases, 1 matrix | `css.transition` |
| [user-select/](user-select/README.md) | property | 8 cases, 1 matrix | `css.user-select` |
| [var/](var/README.md) | value function | 11 cases, 1 matrix | `css.var` in property values |
| [visibility/](visibility/README.md) | property | 9 cases, 1 matrix | `css.visibility` |
| [z-index/](z-index/README.md) | property | 9 cases, 1 matrix | `css.z-index`, which layer gets the click |
