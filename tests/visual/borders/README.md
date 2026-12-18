# visual: borders and radii

Borders (`css.border`) and rounded corners (`css.border-radius`) drawn by the CPU renderer, compared with a browser's screenshot of the same page ([API 2.1](../../../docs/api/02-styles.md#21-a-style-for-one-element-the-css-tag), the page of [3.1](../../../docs/api/03-layout-and-text.md#31-the-rule), `app.pixels()` in [9.3](../../../docs/api/09-testing.md#93-dumps)). The references are listed in the [group README](../README.md#references-needed).

| Case | Category | Check | About |
|---|---|---|---|
| [values-solid](values-solid.kav) | values | image | a 4px solid border |
| [values-dashed](values-dashed.kav) | values | image | a 4px dashed border |
| [values-four-colours](values-four-colours.kav) | values | image | four colours, diagonal joins |
| [values-radius](values-radius.kav) | values | image | 12px corners on a filled box |
| [values-radius-with-border](values-radius-with-border.kav) | values | image | a border on rounded corners |
| [values-elliptical](values-elliptical.kav) | values | image | `40px / 20px` corners |
| [values-circle](values-circle.kav) | values | image | `50%` on a square |
