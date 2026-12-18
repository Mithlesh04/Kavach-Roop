# roop.behaviour.unknown-class

A class that no sheet of the window names is a warning on standard error, printed once per name: `roop: no style sheet has the class "btnn"`. The element shows as if it didn't have that class ([API 2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), choice 6, settled, in the [API README](../../../docs/api/README.md#choices-a-maintainer-settled)). `app.warnings()` gives the same lines ([9.3](../../../docs/api/09-testing.md#93-dumps)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-warnings-list](basic-warnings-list.kav) | basic | positive | two unknown names, three uses, two warnings |
| [edges-once-across-renders](edges-once-across-renders.kav) | edges | positive | three renders, one warning |
| [misuse-misspelled-class](misuse-misspelled-class.kav) | misuse | positive, stderr | `btnn` for `btn`: the stderr line, and the button keeps the plain rule |
