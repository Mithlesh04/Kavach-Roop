# pixels: gradients

Pixels from the CPU surface ([API 2.7](../../../docs/api/02-styles.md#27-how-colours-are-drawn), [9.3](../../../docs/api/09-testing.md#93-dumps)): `linear-gradient` through OKLab, and a hard stop. Expected values were worked out apart, in Python.

| Case | Category | About |
|---|---|---|
| [values-hard-stop](values-hard-stop.kav) | values | Two stops at 50% give a hard edge: the pixel before the middle is all red, the one after all blue. |
| [values-to-right](values-to-right.kav) | values | linear-gradient(to right) mixes blue to red through OKLab, read at each pixel's centre: the first, middle and last pixels. |
