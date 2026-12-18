# roop.App.layout

`app.layout() -> String` prints one line per box, in tree order, indented two spaces a level, starting with `body`: the tag, `#id`, `.class` for each class, then the border box `x,y widthxheight` from the window's top-left. Each line box of text is a line: the text in quotes, then its box. `display: none` leaves an element and its children out; `display: contents` leaves the element out and shows its children at its level; `visibility: hidden` boxes are shown. Numbers are CSS pixels with at most 2 decimals, halves rounded to even, trailing zeros and a trailing `.` removed, and `-0` written `0` ([API 9.3](../../../docs/api/09-testing.md#93-dumps)).

Every case here uses `div` (no default margins) or resets `p`'s margins, so the boxes are worked out by hand with Ahem, 16 px a character.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-two-paragraphs](basic-two-paragraphs.kav) | basic | positive | the API's own example |
| [forms-id-and-classes](forms-id-and-classes.kav) | forms | positive | `div#cart.panel.wide` |
| [attrs-display-none-left-out](attrs-display-none-left-out.kav) | attrs | positive | `display: none` and its children are left out |
| [attrs-display-contents](attrs-display-contents.kav) | attrs | positive | `display: contents` shows the children at its level |
| [attrs-visibility-hidden-kept](attrs-visibility-hidden-kept.kav) | attrs | positive | `visibility: hidden` boxes are shown: they keep their space |
| [nest-text-line-boxes](nest-text-line-boxes.kav) | nest | positive | one line per line box when text wraps |
| [edges-numbers.cases.toml](edges-numbers.cases.toml) | edges | positive, 11 rows | decimals, halves to even, trailing zeros, thirds |
| [edges-negative-zero](edges-negative-zero.kav) | edges | positive | `-0` is written `0` |
| [edges-text-fragments.cases.toml](edges-text-fragments.cases.toml) | edges | positive, 3 rows | a line with only a `br`, a justified line's width, `text-transform` |
| [script-scrolled-positions](script-scrolled-positions.kav) | script | positive | after `Do.Scroll`, boxes show where they are now, outside the scroller's box |
| n/a | edges | | an inline box split over two lines: the order of its fragments' lines and its children's lines is not in the API |
| n/a | nest | | a `window` element's own dump is in [app/window](../../app/window/README.md) |
