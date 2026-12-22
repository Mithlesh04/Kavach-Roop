# 3. Layout and text

## 3.1 The rule

Layout is the web's. Given the same elements, styles and window size, every box has the size and place a browser gives it, in a page built like this:

```html
<!doctype html>
<html><head><style>
  html, body { margin: 0; }
  body { width: 400px; height: 300px; font: 16px/normal Ahem; display: flow-root; }
  /* the controls' default style (catalog ua_style, with font: inherit) */
  /* the window's sheets, then each element's style attribute */
</style></head>
<body><!-- the node given to app.show, as HTML --></body></html>
```

The window is `body`: the node given to `app.show` is its only child, and the window's size is `body`'s size.

- **The window is a block formatting context** (`display: flow-root`): a child's margin never collapses through it, so a `p`'s top margin stays inside the window.
- **The window scrolls** when its content overflows it, as a browser's viewport does. `Do.Scroll(target: "body", dx: 0.0, dy: 100.0)` scrolls it (9.2).
- **Controls** get the catalog's `ua_style` as their default style, ending in `font: inherit`, so a control's text is its parent's font. The oracle page holds the same rules, so a browser's own control styles never decide a result.

This page is also the **web oracle**: the test corpus gets expected layouts from a browser that renders it ([tests/format.md](https://github.com/Mithlesh04/Kavach-Roop/blob/main/tests/format.md#expected-results-from-the-web)).

## 3.2 What is supported

The display types, properties and values are in the catalog's `styles-*.toml` files ([catalog/README.md](https://github.com/Mithlesh04/Kavach-Roop/blob/main/catalog/README.md)). In short:

| Area | Supported | Refused (compile error) |
|---|---|---|
| Display | `block`, `inline`, `inline-block`, `flex`, `inline-flex`, `grid`, `inline-grid`, `none`, `contents`, `list-item` | `table` and its parts, `run-in`, `ruby` |
| Block | Normal flow, margin collapsing, `min-`/`max-` sizes, `box-sizing` | Floats and `clear`, multi-column |
| Flex | Every flexbox property | |
| Grid | Tracks, `fr`, `repeat()`, `minmax()`, named lines and areas, auto placement, `gap` | Subgrid, masonry |
| Position | `static`, `relative`, `absolute`, `fixed` (to the window), `sticky`, `inset` and its sides, `z-index` | |
| Overflow | `visible`, `hidden`, `clip`, `scroll`, `auto`; scroll bars as overlay bars, taking no space | |
| Sizes | `px`, `%`, `em`, `rem`, `vw`, `vh`, `vmin`, `vmax`, `ch`; `calc()`, `min()`, `max()`, `clamp()`; `min-content`, `max-content`, `fit-content`; `aspect-ratio` | Container queries, `cm`, `in`, `pt`, `pc` |
| Logical properties | `block-size`, `inline-size`; `margin-block`, `margin-inline`, `padding-block`, `padding-inline`, `inset-block`, `inset-inline`, and each one's `-start` and `-end` | |
| Angles | `deg`, `turn`, `rad`, `grad` | |
| Effects | | `filter`, `backdrop-filter`, `clip-path`, `mask` (later) |

Logical properties follow `direction`: with `dir: Dir.Rtl`, `margin-inline-start` is the right margin.

```kavach
const row = css"padding-inline: 12px; margin-inline-start: 8px; inset-block-start: 0"
```

Scroll bars are the one place the window differs from a browser's default: they are overlay bars, as on macOS and in many apps, so they take no width. The oracle page sets `scrollbar-width: none` to match.

## 3.3 Text

Text is laid out as CSS's inline formatting context says: line boxes, wrapping at break opportunities, `text-align`, `line-height`, `white-space`, `word-break`, `overflow-wrap`, `text-overflow`, `letter-spacing`, `word-spacing`, `text-indent`, `text-transform`.

- Bidirectional text follows the Unicode Bidirectional Algorithm, and line breaking follows Unicode's line-breaking rules (UAX 9, UAX 14), as browsers do.
- `direction` and `unicode-bidi` work as CSS says. The `dir` attribute (1.3) sets them as HTML's `dir` does: `Dir.Rtl` gives `direction: rtl` and `unicode-bidi: isolate`; `Dir.Auto` takes the direction from the first strong character of the text.
- A grapheme cluster is never split by a line break or a selection (Kavach's `std.text`).
- Shaping uses Kavach's `std.font` (the system only finds fonts and fallbacks, a maintainer's choice of 2026-11-19).

## 3.4 The test font

In a test app (9.1), every font family on every element, controls and `monospace` included, whatever `font-family` names, is **the test font** (the oracle page maps every family to it the same way). It has the metrics of Ahem, the font the web platform's own tests use: each glyph is a square box 1 em wide, with an ascent of 0.8 em and a descent of 0.2 em, so `line-height: normal` is 1 em. Ahem covers only Latin, so the test font is a font made with Ahem's metrics for every code point of Unicode, whatever its script: Hebrew and Arabic are checked too. With the default 16 px, every character is 16 × 16 px. A layout can be worked out by hand:

```kavach
// "Save" in a 16 px font: 4 characters, so 64 × 16 px.
// With padding 4px 8px: the button is 80 × 24 px.
```

Real fonts are checked only in the visual tier of the corpus, with tolerances ([tests/format.md](https://github.com/Mithlesh04/Kavach-Roop/blob/main/tests/format.md#tiers)).

## 3.5 Pixels and scale

Layout is in CSS pixels. A window on a screen with a scale of 1.5 has 1.5 device pixels per CSS pixel, and layout values don't change with the scale. Positions in dumps (9.3) are CSS pixels.
