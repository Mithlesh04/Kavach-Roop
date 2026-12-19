# roop.css_var

`css_var(name, value)` is a style that sets one custom property to a value of the program ([API 2.2](../../../docs/api/02-styles.md#22-values-known-only-while-running-roopstyle)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-a-picked-colour](basic-a-picked-colour.kav) | basic | positive | a colour and a length, inherited and read by a sheet |
| [fails-not-a-variable](fails-not-a-variable.kav) | fails | panic | a name without `--` |
