# roop.App.text

`app.text() -> String` gives the text a person sees, as the DOM's `innerText` of `body` gives it ([API 9.3](../../../docs/api/09-testing.md#93-dumps)): block boundaries and `br` break lines, a `p` adds a blank line before and after itself (those at the ends go), soft wraps add nothing, a text field's value is not part of it, and hidden elements show nothing. White space collapses as CSS's `white-space: normal` says ([API 1.2](../../../docs/api/01-elements.md#12-text)). That `text()` gives hostile text back exactly is in [security/text-never-markup](../../security/text-never-markup/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-inline-elements-share-a-line](basic-inline-elements-share-a-line.kav) | basic | positive | `b` inside a paragraph stays on its line |
| [inputs-lines.cases.toml](inputs-lines.cases.toml) | inputs | positive, 12 rows | one line, collapsed spaces, soft wraps, paragraphs, divs, two texts, `hidden`, `display: none`, `visibility: hidden`, a field's value, `text-transform` |
| [nest-br-ends-a-line](nest-br-ends-a-line.kav) | nest | positive | `br` starts a new line |
