# 2. Styles

**The rule:** every property, value, selector and unit the framework takes behaves exactly as the CSS standards say, in a page that has only those properties. One the framework doesn't support is a compile error, never a property that does something else. The supported list, with each property's values, initial value and whether it inherits, is the catalog's `styles-*.toml` files, split by area ([catalog/README.md](https://github.com/Mithlesh04/Kavach-Roop/blob/main/catalog/README.md)).

## 2.1 A style for one element: the `css` tag

```kavach
use roop.{div, css}

const card = css"padding: 8px 12px; border-radius: 6px; background: #fff"

fn panel() -> roop.Node {
    div(style: card, children: [...])
}
```

- `css"…"` is a tagged literal (Kavach spec 10.15) whose checker gives a `roop.Style` while compiling. The text is a CSS declaration list: what goes between `{` and `}` in a rule.
- Each problem is a compile error at its place in the text. Its Kavach code is `literal` (Kavach spec 13.6), and its message starts with the problem's kind in brackets: `[css-bad-value] display takes block, inline, …`. Tests name both: `// error: literal/css-bad-value`.

| Problem | Kind | Example |
|---|---|---|
| A property not in the catalog | `css-unknown-property` | `colr: red` |
| A property the framework refuses (floats, tables, …) | `css-unsupported` | `float: left` |
| A value the property doesn't take | `css-bad-value` | `display: flexx` |
| A unit not in the catalog | `css-bad-unit` | `width: 10pc` |
| Broken syntax | `css-syntax` | `padding 8px` |

- A declaration written twice keeps the last one, as in CSS. Keywords are read without regard to case, as CSS reads them: `display: FLEX` is `display: flex`.
- `display: table` and its parts, `column-count` and the other multi-column properties, and `cursor: url(…)` are `css-unsupported` (the catalog's `refused.toml`). So are `filter`, `backdrop-filter`, `clip-path` and `mask`, for now: they come later.
- What only a running program can know is not checked: a `var(--x)` with no rule in view, or an `animation-name` no `@keyframes` declares. They act as CSS says: an unset variable makes the declaration invalid at computed-value time, and an unknown animation runs nothing.
- `!important` is a `css-unsupported` error: the order of 2.4 is the whole cascade.

## 2.2 Values known only while running: `roop.style`

A `css` literal can't hold values worked out while the program runs (a tag that gives its value takes no parameters, Kavach spec 10.15). `roop.style(...)` takes every property as a named argument with a typed value:

```kavach
use roop.{style, px, pct, rgb}

fn bar(done: Float) -> roop.Node {
    div(style: style(width: pct(done * 100.0), height: px(4), background: rgb(30, 140, 60)), children: [])
}
```

- The argument names are the property names with `-` made `_`: `border_radius`, `flex_direction`.
- Value types:

| Values | Type | Written |
|---|---|---|
| Lengths and percentages | `roop.Length` | `px(4)`, `pct(50)`, `ems(1.5)`, `rem(2)`, `vw(10)`, `vh(10)`, `auto()` |
| Colours | `roop.Color` | `rgb(30, 140, 60)`, `rgba(30, 140, 60, 0.5)` (alpha a `Float` from 0 to 1), `hex("#1e8c3c")`, and each CSS colour name as a constant of module `roop.colors`: `colors.rebeccapurple` |
| A keyword property's keywords | one union per property, named after it in UpperCamelCase | each keyword in UpperCamelCase: `roop.Display.InlineBlock`, `roop.FlexDirection.RowReverse`, `roop.Cursor.Pointer` |
| Plain numbers (`opacity`, `flex-grow`, `line-height` without a unit) | `Float` | `opacity: 0.5` |
| Whole numbers (`z-index`, `order`) | `Int` | `z_index: 3` |
| Times | `roop.Time` | `ms(200)`, `s(1.5)` |

- A value the property can't take, worked out while running (a negative `px` for `padding`), is ignored, as CSS ignores an invalid declaration, and prints a warning on standard error once per property: `roop: padding can't be -4px; ignored`.
- A shorthand sets each of its longhands, so in `a.merge(b)` a shorthand in `b` replaces the longhands `a` set, and a longhand in `b` replaces that part of a shorthand in `a`.
- `px`, `pct` and the other lengths take an `Int` or a `Float`: `px(4)`, `px(width)`, `pct(done * 100.0)`.
- `a.merge(b)` gives a style with both; where both set a property, `b`'s wins: `card.merge(style(width: px(w)))`.
- **A variable with a value of the program:** `css_var("--accent", hex(picked))` gives a style that sets one custom property, as `css"--accent: #2563eb"` does for a fixed value. The value is a `Color`, `Length`, `Time`, `Int` or `Float`. It takes no text, so nothing a person typed can become CSS. A name that doesn't start with `--` is a panic.
- A `css` literal and the same declarations through `style` give equal values: `css"width: 4px" == style(width: px(4))` is `true`.

## 2.3 Style sheets and classes: the `sheet` tag

```kavach
use roop.{sheet}

const buttons = sheet".btn { padding: 6px 12px; background: var(--accent); color: white } .btn:hover { background: #1d4ed8 }"
const theme = sheet":root { --accent: #2563eb } @media (prefers-color-scheme: dark) { :root { --accent: #60a5fa } }"
```

- `sheet"…"` gives a `roop.Sheet` while compiling. Text in quotes is raw, so `{` and `}` are written as they are (Kavach spec 10.15).
- **Over several lines**, a sheet is written with backticks, `` sheet`…` ``. The `sheet` tag is declared without `param`, so Kavach reads its backtick template raw (Kavach spec 10.15): `{` and `}` are plain characters, and escapes are still read. Plain braces work:

```kavach
const buttons = sheet`
    .btn { padding: 6px 12px; background: var(--accent) }
    .btn:hover { background: #1d4ed8 }
`
```
- A sheet has the problems of 2.1 and these:

| Problem | Kind | Example |
|---|---|---|
| A selector the framework doesn't take | `css-unsupported-selector` | `div > p + span`, `:has(.x)` |
| An at-rule it doesn't take | `css-unsupported` | `@import`, `@layer` |

- **Selectors** taken: a class (`.btn`), several classes (`.btn.primary`), an element name (`button`), an id (`#save`), `:root`, `*`, and these after any of them: `:hover`, `:active`, `:focus`, `:focus-visible`, `:focus-within`, `:disabled`, `:checked`, `:first-child`, `:last-child`, `:nth-child(an+b)`, `:not(simple)`, `::placeholder`. A descendant selector (`.menu .item`), a child selector (`.menu > .item`) and a selector list (`h1, h2`) are taken. The others in the catalog's `selectors` table are refused.
- **At-rules** taken: `@media` with `prefers-color-scheme`, `prefers-reduced-motion`, `prefers-contrast`, `min-width`, `max-width`, `min-height`, `max-height` and `and`; `@keyframes`. A program's own fonts are given to `roop.open`, not by `@font-face` (7.4).
- **Custom properties** (`--name`) and `var()` work as in CSS: they inherit, and `var(--x, fallback)` takes the fallback when `--x` isn't set. A `var()` naming a variable no rule declares is not a compile error, since another sheet may declare it.
- A window's sheets are given when it opens, `roop.open(styles: [base, app_styles])`, and can change with `app.set_styles([...])`, from a handler, an effect or the loop between `wait` and `show`, never inside a component's render (a panic, as for state). A change makes the next `wait` give `true`.
- The window's canvas is white where nothing paints it, as a browser's is.
- A class no sheet of the window names is a warning on standard error, printed once per name: `roop: no style sheet has the class "btnn"`. The element shows as if it didn't have that class.

## 2.4 Which declaration wins

As CSS's cascade, with no origins but these, weakest first:

1. The default style of each element, as the HTML standard's rendering section gives it (the `ua_style` field in the catalog). A control's ends with `font: inherit`, unlike a browser's (3.1).
2. The window's sheets, by specificity, then by order: a later sheet, and a later rule in one sheet, wins a tie.
3. The element's `style` attribute.

Inherited properties pass to children as CSS says. `inherit`, `initial` and `unset` are taken as values of every property.

## 2.5 Utility classes: the `tw` tag

`tw"flex gap-2 p-4 rounded-md bg-white"` gives a `roop.Style` while compiling, from Tailwind CSS's utility names: each name stands for the declarations Tailwind's documentation gives it. The taken names, with their declarations, are the catalog's `utilities-*.toml` files, one per family ([catalog/README.md](https://github.com/Mithlesh04/Kavach-Roop/blob/main/catalog/README.md)). There is no preflight (Tailwind's base sheet): each `border*` width utility also sets `border-style: solid` for the sides it sets, so `tw"border"` alone shows a border, as it does with preflight. A name not in it is a compile error of kind `tw-unknown-class` (code `literal`), whose hint is the nearest name. A variant not in the catalog, or not listed for that utility, is kind `tw-unknown-variant`. The utilities' declarations are joined in the order written, so where two set the same property the later one wins: `tw"p-2 p-4"` has `padding: 1rem`. (Tailwind decides by its own stylesheet order instead; writing two that clash is almost always a mistake, so a `habits` case covers it.) Variants (`hover:`, `focus:`, `dark:`, `md:`) are taken where the catalog lists them.

## 2.6 Transitions and animations

`transition` and `@keyframes` with `animation` work as CSS says, timed by the window's clock. Under `prefers-reduced-motion: reduce`, they run only as a sheet's `@media` rules say: the framework adds nothing of its own. In tests the clock is frozen and moves only by `Do.Wait` (9.2), so a value halfway through a transition is exact.

## 2.7 How colours are drawn

Solid colours look as in a browser. **Half-transparent colours mix as light,** not by their numbers as browsers mix them ([rendering.md](../design/rendering.md#4-pixels)). A fade, a shadow or a smooth edge is therefore lighter than in a browser, and right.

| On white | Browser | Roop |
|---|---|---|
| `#000000` at `opacity: 0.5` | 128 128 128 | 188 188 188 |
| `#2563eb` at `opacity: 0.5` | 146 177 245 | 189 198 245 |

- **Gradients** mix through OKLab, so each step looks equally large: the middle of `linear-gradient(to right, #2563eb, #dc2626)` is `146 96 150`.
- **A shadow or a tint copied from a web page** or a design tool looks lighter, as its opacity was chosen by eye for the other way of mixing. Give it a higher opacity.
- `app.style(...)` gives the values written; only pixels differ.
