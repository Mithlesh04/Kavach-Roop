# visual: gradients

`linear-gradient()` and `radial-gradient()` in `background-image`, drawn by the CPU renderer and compared with a browser's screenshot ([API 2.1](../../../docs/api/02-styles.md#21-a-style-for-one-element-the-css-tag), [9.3](../../../docs/api/09-testing.md#93-dumps)). Colours between stops are interpolated in sRGB, as CSS Images 3 says for these functions. The references are listed in the [group README](../README.md#references-needed).

| Case | Category | Check | About |
|---|---|---|---|
| [values-to-right](values-to-right.kav) | values | image | two colours, left to right |
| [values-angle](values-angle.kav) | values | image | `45deg` |
| [values-three-stops](values-three-stops.kav) | values | image | a middle stop at 50% |
| [values-hard-stop](values-hard-stop.kav) | values | image | two stops at one place |
| [values-radial](values-radial.kav) | values | image | `radial-gradient(circle, …)` |
