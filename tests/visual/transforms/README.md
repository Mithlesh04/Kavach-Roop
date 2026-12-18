# visual: transforms

`transform` and `transform-origin` drawn by the CPU renderer and compared with a browser's screenshot ([API 2.1](../../../docs/api/02-styles.md#21-a-style-for-one-element-the-css-tag), [9.3](../../../docs/api/09-testing.md#93-dumps)). A transform changes what is drawn, never the layout around it. The references are listed in the [group README](../README.md#references-needed).

| Case | Category | Check | About |
|---|---|---|---|
| [values-translate-fraction](values-translate-fraction.kav) | values | image | moved by parts of a pixel |
| [values-rotate](values-rotate.kav) | values | image | `rotate(45deg)` |
| [values-scale](values-scale.kav) | values | image | `scale(1.5)` drawn over the next box |
| [values-skew](values-skew.kav) | values | image | `skewX(20deg)` |
| [values-origin](values-origin.kav) | values | image | `transform-origin: top left` |
