# text

Inline layout: how text fills line boxes, wraps, keeps or collapses white space, aligns, spaces, indents, changes case, crosses inline elements and `br`, orders mixed scripts, and keeps grapheme clusters whole ([API 3.3, 3.4](../../docs/api/03-layout-and-text.md#33-text)). Text is Ahem, 16x16px a character at the default size.

`app.text()` is `innerText` ([API 9.3](../../docs/api/09-testing.md#93-dumps)): it keeps `br` and preserved line breaks but not soft wraps, so where lines wrap is read from `app.layout()`, whose text fragments are the boxes `Range.getClientRects()` gives. Hand-worked cases print `app.text()` or `app.box(...)` where those are certain; wrapped lines come from the web oracle.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [wrapping/](wrapping/README.md) | behaviour | 1 case, 1 table, 1 matrix | wrapping at spaces and hyphens |
| [word-breaking/](word-breaking/README.md) | behaviour | 1 case, 1 table, 1 matrix | word-break, overflow-wrap, long words |
| [white-space/](white-space/README.md) | behaviour | 2 tables, 1 matrix | the six white-space modes |
| [text-align/](text-align/README.md) | behaviour | 1 table, 1 matrix | left, right, center, start, end, justify |
| [line-height/](line-height/README.md) | behaviour | 1 table, 1 matrix | line box heights |
| [spacing/](spacing/README.md) | behaviour | 1 table, 1 matrix | letter-spacing, word-spacing |
| [text-indent/](text-indent/README.md) | behaviour | 1 table | the first line's indent |
| [text-transform/](text-transform/README.md) | behaviour | 1 case, 1 table | uppercase, lowercase, capitalize |
| [inline-elements/](inline-elements/README.md) | behaviour | 1 table, 1 matrix | span, b, a, em, code, small in a line |
| [line-breaks/](line-breaks/README.md) | behaviour | 1 case, 1 table, 1 matrix | `br()` |
| [bidi/](bidi/README.md) | behaviour | 1 case, 2 tables | Hebrew and Arabic mixed with English; right-to-left paragraphs |
| [graphemes/](graphemes/README.md) | behaviour | 1 table | emoji, combining marks and flags never split |
| [empty-text/](empty-text/README.md) | behaviour | 2 cases, 1 matrix | empty and space-only text |
