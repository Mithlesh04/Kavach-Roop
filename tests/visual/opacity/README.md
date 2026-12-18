# visual: opacity

`opacity` drawn by the CPU renderer and compared with a browser's screenshot ([API 2.1](../../../docs/api/02-styles.md#21-a-style-for-one-element-the-css-tag), [9.3](../../../docs/api/09-testing.md#93-dumps)). Opacity applies to an element and its children as one group, as CSS Color 4 says. The references are listed in the [group README](../README.md#references-needed).

| Case | Category | Check | About |
|---|---|---|---|
| [values-half](values-half.kav) | values | image | 0.5 over white |
| [values-group](values-group.kav) | values | image | overlapping children fade as one |
| [values-over-colour](values-over-colour.kav) | values | image | 0.25 over a blue box |
| [values-text](values-text.kav) | values | image | Ahem text at 0.6 |
