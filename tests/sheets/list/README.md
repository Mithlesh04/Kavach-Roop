# css.selector.list

A selector list, `h1, h2`, gives one rule to every element any of its selectors matches ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). Each selector in the list keeps its own specificity, as Selectors 4 says. A list inside `:not(…)` is still refused: [refused-selectors/](../refused-selectors/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-two-headings](basic-two-headings.kav) | basic | positive | `h1, h2` styles both headings |
| [edges-each-selector-weighs-alone](edges-each-selector-weighs-alone.kav) | edges | positive | `.btn, #save` beats a later `.primary` only where `#save` matches |
| [values-selectors.cases.toml](../values-selectors.cases.toml) | values | web oracle | `.note, .done` and `#tea, #juice` against one tree |
