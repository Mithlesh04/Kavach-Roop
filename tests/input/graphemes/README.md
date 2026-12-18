# roop.behaviour.graphemes

Selections and caret steps in a text field never split a grapheme cluster ([API 5.5](../../../docs/api/05-events-and-input.md#55-text-editing), [API 3.3](../../../docs/api/03-layout-and-text.md#33-text)), Backspace and Delete remove one whole cluster, and `Do.Type` types one cluster per key press, all in one event with no render between them ([API 9.2](../../../docs/api/09-testing.md#92-scripted-events-do)). The texts are written with escapes, so the cases show exactly which code points each cluster holds. The Devanagari conjunct rows follow Unicode 15.1's rule that keeps a conjunct in one cluster; Backspace removing the whole conjunct is the framework's rule, where some browsers remove one code point.

| Case | Category | Check | About |
|---|---|---|---|
| [edges-typing.cases.toml](edges-typing.cases.toml) | edges | positive, 9 rows | one `on_input` per cluster: accents, emoji sequences, flags, a conjunct |
| [edges-caret.cases.toml](edges-caret.cases.toml) | edges | positive, 16 rows | arrows, Shift+ArrowLeft, Backspace and Delete act on whole clusters |
