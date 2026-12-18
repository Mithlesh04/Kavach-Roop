# sheets

Style sheets and the cascade ([API 2.1 to 2.4 and 2.6](../../docs/api/02-styles.md)): every selector form the `sheet` tag takes and the ones it refuses, specificity and order, the three layers of the cascade, custom properties, `@media`, `@keyframes`, the `css` and `sheet` tags themselves, and the warning for an unknown class. Single properties are in `styles/`; the `tw` tag is in [tw/](../tw/README.md).

Most cases print `app.style(target, property)`, the browser's `getComputedStyle` text ([9.3](../../docs/api/09-testing.md#93-dumps)), worked out by hand from the CSS standards with values that leave no doubt (colours written as `rgb()`, lengths in `px`). The table over every selector form takes its results from the web oracle instead. State selectors are driven by scripted events (`Do.Hover`, `Do.PointerDown`, `Do.Tab`, `Do.Click`); their results are worked by hand too, and the oracle, which plays the same events, can check them later. Sheets are written on one line, in quotes, where braces need no escape ([sheet-tag/](sheet-tag/README.md) has the form over lines).

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [values-selectors.cases.toml](values-selectors.cases.toml) | values | web oracle, 22 rows | every taken selector form against one small menu |
| [class/](class/README.md) | selector | 3 cases | `.btn`, `.btn.primary` |
| [element/](element/README.md) | selector | 1 case | `button` |
| [id/](id/README.md) | selector | 1 case | `#total` |
| [root/](root/README.md) | selector | 1 case | `:root` |
| [universal/](universal/README.md) | selector | 1 case | `*` |
| [hover/](hover/README.md) | selector | 6 cases | `:hover` with `Do.Hover` and `Do.Unhover` |
| [active/](active/README.md) | selector | 5 cases | `:active` with `Do.PointerDown` and `Do.PointerUp` |
| [focus/](focus/README.md) | selector | 7 cases | `:focus` by click, Tab and script |
| [focus-visible/](focus-visible/README.md) | selector | 5 cases | `:focus-visible`: Tab against click |
| [focus-within/](focus-within/README.md) | selector | 1 case | `:focus-within` |
| [disabled/](disabled/README.md) | selector | 1 case | `:disabled` |
| [checked/](checked/README.md) | selector | 2 cases | `:checked`, by attribute and after a click |
| [first-child/](first-child/README.md) | selector | 1 case | `:first-child` |
| [last-child/](last-child/README.md) | selector | 1 case | `:last-child` |
| [nth-child/](nth-child/README.md) | selector | 17 cases | `:nth-child(an+b)`, a table of its forms |
| [not/](not/README.md) | selector | 1 case | `:not(simple)` |
| [placeholder/](placeholder/README.md) | selector | 1 case | `::placeholder` |
| [descendant/](descendant/README.md) | selector | 1 case | `.menu .item` |
| [child/](child/README.md) | selector | 1 case | `.menu > .item` |
| [list/](list/README.md) | selector | 2 cases | `h1, h2` |
| [refused-selectors/](refused-selectors/README.md) | selector | 18 cases | every refused form: `literal/css-unsupported-selector` |
| [specificity/](specificity/README.md) | behaviour | 38 cases | two rules × specificity, in one sheet and in two |
| [cascade/](cascade/README.md) | behaviour | 22 cases | default style < sheets < `style`; `inherit`, `initial`, `unset` |
| [set-styles/](set-styles/README.md) | method | 2 cases | `app.set_styles` between renders |
| [custom-properties/](custom-properties/README.md) | feature | 15 cases | `--name`, `var()`, fallbacks, inheritance, an unset variable with no fallback |
| [media/](media/README.md) | at-rule | 16 cases | `@media`: each feature, flipped by `Do.Resize` and `Do.Prefs` |
| [keyframes/](keyframes/README.md) | at-rule | 18 cases | `@keyframes` and `animation`, sampled with `Do.Wait` |
| [unknown-class/](unknown-class/README.md) | behaviour | 3 cases | the warning once per name, and `app.warnings()` |
| [css-tag/](css-tag/README.md) | tag | 24 cases | `css"…"`: its problems, duplicates, keyword case, equal to `style(...)` |
| [sheet-tag/](sheet-tag/README.md) | tag | 14 cases | `sheet"…"` and `` sheet`…` ``: braces over lines, refused at-rules, `!important`, duplicates |
