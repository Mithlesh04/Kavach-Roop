# Text never becomes markup

`text(value)` is shown exactly as given, never read as markup: `text("<b>hi</b>")` shows the seven characters `<b>hi</b>`, and there is no way to put markup in from a string ([API 1.2](../../../docs/api/01-elements.md#12-text)). These cases feed it what attacks on web pages use, and check that a person and a screen reader get the same characters back.

Strings in `inputs-hostile-text` are at most 25 characters with no doubled spaces, so each is one line of the 400 px test window (Ahem, 16 px a character) and white space collapsing changes nothing. Bidirectional controls are checked through the accessibility dump, whose names keep the order the text was written in.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-script-tag-shown](basic-script-tag-shown.kav) | basic | positive | a script tag is shown as text |
| [inputs-hostile-text.cases.toml](inputs-hostile-text.cases.toml) | inputs | positive, 13 rows | tags, comments, entities, CSS, braces, backslashes, format specifiers |
| [a11y-names-exact.cases.toml](a11y-names-exact.cases.toml) | a11y | positive, 6 rows | bidirectional overrides, isolates and embeddings, a joiner, a tag in a button's name |
| [edges-unprintable-and-long.cases.toml](edges-unprintable-and-long.cases.toml) | edges | positive, 6 rows | NUL, a control character, 10,000 characters, a combining mark, bidirectional text in logical order |
