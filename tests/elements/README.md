# elements

Every element of the first release but the desktop kind (`app/`) and `img`, `video` and `canvas` (`media/`): one folder each, item ID `roop.<element>` ([format.md](../format.md#item-ids)). What all elements share is written once, in tables and matrices at the top of this folder; a matrix with `from = "elements"` takes its elements from [catalog/elements.toml](../../catalog/README.md#the-elements), so a new element gets those cases without a new file. Each folder's README lists its own cases and its rows in the shared files.

Elements are functions ([API 1](../../docs/api/01-elements.md)); the cases print the dumps of [API 9.3](../../docs/api/09-testing.md#93-dumps). Layouts worked by hand use the reset sheet `* { margin: 0; padding: 0; border: 0 }` and whole-pixel Ahem sizes; anything else takes its expected result from the web oracle (`expect_from = "web"`). Controls are always named, as an unnamed control prints a warning ([8.5](../../docs/api/08-accessibility.md#85-mistakes)).

## Shared files

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [attrs-global.matrix.toml](attrs-global.matrix.toml) | attrs | positive, matrix | every container, text and inline element × every attribute of 1.3, in the tree dump |
| [attrs-global-controls.matrix.toml](attrs-global-controls.matrix.toml) | attrs | positive, matrix | every control but `meter` × every attribute of 1.3, beside `label` |
| [attrs-void.cases.toml](attrs-void.cases.toml) | attrs | positive, 7 rows | `br` and `hr` with attributes |
| [attrs-hidden.matrix.toml](attrs-hidden.matrix.toml) | attrs | positive, matrix | `hidden: true` on every element but `meter`: no space, no a11y node |
| [attrs-dir.cases.toml](attrs-dir.cases.toml) | attrs | positive, 5 rows | `dir`: `Ltr`, `Rtl`, `Auto` with Latin and Hebrew text: direction and where the line starts |
| [defaults.matrix.toml](defaults.matrix.toml) | defaults | web, matrix | every element holding a text: display, box and role from the oracle |
| [defaults-controls.cases.toml](defaults-controls.cases.toml) | defaults | web, 9 rows | the controls: display, box and role from the oracle |
| [defaults-headings.cases.toml](defaults-headings.cases.toml) | defaults | positive, 6 rows | h1 to h6: block, bold, font size |
| [defaults-phrasing.cases.toml](defaults-phrasing.cases.toml) | defaults | positive, 12 rows | inline elements' default styles |
| [basic-headings.cases.toml](basic-headings.cases.toml) | basic | positive, 6 rows | each heading before a paragraph |
| [basic-phrasing.cases.toml](basic-phrasing.cases.toml) | basic | positive, 13 rows | each inline element inside a sentence |
| [layout-blocks.cases.toml](layout-blocks.cases.toml) | layout | positive, 11 rows | block elements stack, margins reset |
| [layout-headings.cases.toml](layout-headings.cases.toml) | layout | positive, 3 rows | h1, h2, h4 boxes, margins reset |
| [layout-phrasing.cases.toml](layout-phrasing.cases.toml) | layout | positive, 6 rows | inline boxes as wide as their text |
| [events-click.cases.toml](events-click.cases.toml) | events | positive, 35 rows | `on_click` on every element that holds text |
| [a11y-roles.cases.toml](a11y-roles.cases.toml) | a11y | positive, 17 rows | landmarks, paragraph, group, and generic elements left out |
| [a11y-headings.cases.toml](a11y-headings.cases.toml) | a11y | positive, 6 rows | `heading` with its level |
| [a11y-label.cases.toml](a11y-label.cases.toml) | a11y | positive, 9 rows | `label` names landmarks, groups, buttons, links |
| [edges-text-not-markup.matrix.toml](edges-text-not-markup.matrix.toml) | edges | positive, matrix | 33 elements × 6 texts that look like markup |
| [misuse-string-child.cases.toml](misuse-string-child.cases.toml) | misuse | negative, 39 rows | a `String` in `children`: `type-mismatch`, fixed with `text()` |
| [misuse-void-children.cases.toml](misuse-void-children.cases.toml) | misuse | negative, 3 rows | children on `br`, `hr`, `input`: `arguments` |
| [misuse-headings.cases.toml](misuse-headings.cases.toml) | misuse | negative, 6 rows | `heading(level: n)` instead of `hn` |

## Elements

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [div/](div/README.md) | element | 25 | `roop.div`; the inputs, places and edges of children for every container |
| [section/](section/README.md) | element | 3 | `roop.section` |
| [article/](article/README.md) | element | 2 | `roop.article` |
| [aside/](aside/README.md) | element | 1 | `roop.aside` |
| [header/](header/README.md) | element | 1 | `roop.header` |
| [footer/](footer/README.md) | element | 1 | `roop.footer` |
| [nav/](nav/README.md) | element | 2 | `roop.nav` |
| [main/](main/README.md) | element | 2 | `roop.main`, always called as `roop.main` |
| [form/](form/README.md) | element | 9 | `roop.form` |
| [fieldset/](fieldset/README.md) | element | 4 | `roop.fieldset` |
| [ul/](ul/README.md) | element | 4 | `roop.ul` |
| [ol/](ol/README.md) | element | 5 | `roop.ol`, and the list markers of ul and ol |
| [li/](li/README.md) | element | 2 | `roop.li` |
| [details/](details/README.md) | element | 13 | `roop.details` |
| [summary/](summary/README.md) | element | 1 | `roop.summary` |
| [dialog/](dialog/README.md) | element | 10 | `roop.dialog` |
| [p/](p/README.md) | element | 7 | `roop.p` |
| [h1/](h1/README.md) | element | 1 | `roop.h1`; the six headings share the tables above |
| [h2/](h2/README.md) | element | 0 | `roop.h2` |
| [h3/](h3/README.md) | element | 0 | `roop.h3` |
| [h4/](h4/README.md) | element | 0 | `roop.h4` |
| [h5/](h5/README.md) | element | 0 | `roop.h5` |
| [h6/](h6/README.md) | element | 0 | `roop.h6` |
| [pre/](pre/README.md) | element | 2 | `roop.pre` |
| [blockquote/](blockquote/README.md) | element | 2 | `roop.blockquote` |
| [label/](label/README.md) | element | 4 | `roop.label` |
| [legend/](legend/README.md) | element | 1 | `roop.legend` |
| [span/](span/README.md) | element | 2 | `roop.span` |
| [a/](a/README.md) | element | 9 | `roop.a` |
| [b/](b/README.md) | element | 1 | `roop.b` |
| [strong/](strong/README.md) | element | 0 | `roop.strong`; shared tables only |
| [i/](i/README.md) | element | 1 | `roop.i` |
| [em/](em/README.md) | element | 1 | `roop.em` |
| [code/](code/README.md) | element | 1 | `roop.code` |
| [small/](small/README.md) | element | 0 | `roop.small`; shared tables only |
| [mark/](mark/README.md) | element | 1 | `roop.mark` |
| [sub/](sub/README.md) | element | 1 | `roop.sub` |
| [sup/](sup/README.md) | element | 1 | `roop.sup` |
| [kbd/](kbd/README.md) | element | 1 | `roop.kbd` |
| [button/](button/README.md) | element | 16 | `roop.button` |
| [input/](input/README.md) | element | 43 | `roop.input` and `roop.InputKind` |
| [textarea/](textarea/README.md) | element | 3 | `roop.textarea` |
| [select/](select/README.md) | element | 6 | `roop.select` |
| [option/](option/README.md) | element | 1 | `roop.option` |
| [progress/](progress/README.md) | element | 2 | `roop.progress` |
| [meter/](meter/README.md) | element | 1 | `roop.meter` |
| [br/](br/README.md) | element | 5 | `roop.br` |
| [hr/](hr/README.md) | element | 5 | `roop.hr` |
| [text/](text/README.md) | element | 3 | `roop.text` |
| [fragment/](fragment/README.md) | element | 1 | `roop.fragment`; components that give one are in [components/](../components/README.md) |
| [nothing/](nothing/README.md) | element | 1 | `roop.nothing` |

The counts are the cases of each folder's own files; the shared files above add an element's rows to it.
