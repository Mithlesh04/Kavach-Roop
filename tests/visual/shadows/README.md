# visual: shadows

`box-shadow` drawn by the CPU renderer, compared with a browser's screenshot ([API 2.1](../../../docs/api/02-styles.md#21-a-style-for-one-element-the-css-tag), [9.3](../../../docs/api/09-testing.md#93-dumps)). A blurred shadow is where renderers differ most: the CSS standard asks for a Gaussian blur whose standard deviation is half the blur radius. The references are listed in the [group README](../README.md#references-needed).

| Case | Category | Check | About |
|---|---|---|---|
| [values-offset](values-offset.kav) | values | image | moved, no blur |
| [values-blur](values-blur.kav) | values | image | 12px blur, see-through colour |
| [values-spread](values-spread.kav) | values | image | a ring from spread alone |
| [values-inset](values-inset.kav) | values | image | `inset` with spread |
| [values-rounded](values-rounded.kav) | values | image | blur around rounded corners |
