# roop.sheet

`sheet"…"` and `` sheet`…` `` give a `roop.Sheet` while compiling: rules, `@media` and `@keyframes` ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag)). A sheet has the problems of the `css` tag ([2.1](../../../docs/api/02-styles.md#21-a-style-for-one-element-the-css-tag)), and two more: a refused selector ([refused-selectors/](../refused-selectors/README.md)) and a refused at-rule. A `var()` naming no declared variable is not one of them ([custom-properties/](../custom-properties/README.md)).

Text in quotes is raw, so a sheet on one line writes its braces as they are. Over lines, a sheet is a tagged template (Kavach spec 1.7, 10.15); the `sheet` tag takes no parameters, so its template reads `{` and `}` as text too, and escapes such as `\{` are still read.

| Case | Category | Check | About |
|---|---|---|---|
| [forms-quotes-and-backticks](forms-quotes-and-backticks.kav) | forms | positive | one sheet in quotes, one over lines with `\{` and `\}` |
| [forms-plain-braces-over-lines](forms-plain-braces-over-lines.kav) | forms | positive | a sheet over lines with plain braces and a nested `@media` rule |
| [edges-duplicate-in-rule](edges-duplicate-in-rule.kav) | edges | positive | a declaration twice in one rule: the last wins |
| [misuse.cases.toml](misuse.cases.toml) | misuse | negative, 11 rows | `@import`, `@layer`, `@font-face`, `@supports`, `@container`, `!important`, `float`, and the `css` tag's kinds inside a rule |
| n/a | misuse | | a value put into a sheet: `{done}` in a backtick sheet is now CSS text, and which kind a `{}` block in a value gets is not settled |
