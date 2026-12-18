# habits/css

What people used to CSS write in roop's `css` and `sheet` tags. Every property, value and selector the framework takes behaves as CSS says; what it can't match it refuses while compiling, with the code `literal` and a kind in brackets (API 2.1), so a test names both: `// error: literal/css-unsupported`. Each `misuse` case has a `Fix:`. API [2.1](../../../docs/api/02-styles.md#21-a-style-for-one-element-the-css-tag), [2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), [3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported).

| Case | Category | Check | About |
|---|---|---|---|
| [misuse-declarations.cases.toml](misuse-declarations.cases.toml) | misuse | negative, 9 rows | `!important`, `display: table`, `column-count`, `cursor: url()`, `width: 10`, `pt`, `in`, `-webkit-` names, a rule inside `css` |
| [misuse-sheets.cases.toml](misuse-sheets.cases.toml) | misuse | negative, 6 rows | `@import`, `@font-face`, `h2 + p`, `:has()`, `@container`, `@layer` |
| [misuse-float-for-columns](misuse-float-for-columns.kav) | misuse | negative | `float: left` for a sidebar; a flex row instead |
| [recipes-sheet-over-lines](recipes-sheet-over-lines.kav) | recipes | positive | a sheet over lines in backticks, braces as they are |
| [misuse-misspelt-class](misuse-misspelt-class.kav) | misuse | warning (run time) | an unknown class: unstyled, one warning |
| [recipes-center-a-box](recipes-center-a-box.kav) | recipes | positive | `margin: 0 auto` centres a block |
| [misuse-tw-clashing-utilities](misuse-tw-clashing-utilities.kav) | misuse | positive (surprise) | `tw"p-2 p-4"`: the later utility wins, not Tailwind's stylesheet order |

- `width: 10` is marked `css-bad-value`: CSS reads a number without a unit as an invalid length, so it is a value the property doesn't take. The catalog's `bad` field for `width` settles it.
- A misspelt `var()` is not a compile error (API 2.3): another sheet may declare it, so it acts as CSS says, invalid at computed-value time.
- A sheet over lines is written in backticks with plain braces: `sheet` takes no `param`, so Kavach reads its template raw (Kavach spec 10.15).
