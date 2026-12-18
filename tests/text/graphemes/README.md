# roop.behaviour.graphemes

A grapheme cluster, what a person sees as one character (an emoji joined with ZWJ, a letter with a combining mark, a flag of two regional indicators, an emoji with a skin tone), is never split by a line break ([API 3.3](../../../docs/api/03-layout-and-text.md#33-text), UAX 29, CSS Text 3 section 5). The cases give each cluster a box one character wide and `word-break: break-all`, so every cluster must end up alone on its line whatever its width, and a split one would show as a line of its own.

The characters are written with escapes: `\u{…}` in the Kavach template, and TOML's `\u` and `\U` in the expected lines.

| Case | Category | Check | About |
|---|---|---|---|
| [layout-never-split.cases.toml](layout-never-split.cases.toml) | layout | positive, 6 rows, web | plain letters, ZWJ emoji, a combining mark, a flag, a skin tone, a family |
| n/a | basic | | the table's first row is the simplest use |
| n/a | misuse | | a cluster has no wrong form |
