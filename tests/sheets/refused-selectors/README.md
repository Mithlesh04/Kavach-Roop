# Refused selectors

Every selector form not in the list of [API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag) is a compile error of kind `css-unsupported-selector`, code `literal`, at the sheet that holds it. Each row's `Fix:` writes a taken form that styles the same paragraph, or says why there is none in CSS. The rows' items are the refused forms, `css.selector.has` and the others, so each refused form has its own ID.

| Case | Category | Check | About |
|---|---|---|---|
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 18 rows | sibling combinators, attributes, `:has`, `:is`, `:where`, lists and complex selectors in `:not`, `-of-type`, `:nth-last-child`, `:only-child`, `:empty`, `:visited`, `::before`, `::selection` |
