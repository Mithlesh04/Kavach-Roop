# pixels: shadows

Pixels from the CPU surface ([API 2.7](../../../docs/api/02-styles.md#27-how-colours-are-drawn), [9.3](../../../docs/api/09-testing.md#93-dumps)): `box-shadow` blurred and sharp. Expected values were worked out apart, in Python.

| Case | Category | About |
|---|---|---|
| [values-blur](values-blur.kav) | values | A 12px blur is a Gaussian of 6px, here exact for a square box, and its rgba(15, 23, 42, 0.4) mixes with white as light. |
| [values-offset](values-offset.kav) | values | A shadow with no blur is a sharp copy of the box, 6px right and down, drawn only outside the box. |
