# pixels: text

Pixels from the CPU surface ([API 2.7](../../../docs/api/02-styles.md#27-how-colours-are-drawn), [9.3](../../../docs/api/09-testing.md#93-dumps)): the test font's letters on whole and half pixels. Expected values were worked out apart, in Python.

| Case | Category | About |
|---|---|---|
| [values-half-pixel](values-half-pixel.kav) | values | Text moved half a pixel right: the first letter's left edge covers half a pixel, mixed half as light. |
| [values-whole-pixels](values-whole-pixels.kav) | values | The test font at 16px on whole pixels: each letter is a sharp square, its pixels the text colour. |
