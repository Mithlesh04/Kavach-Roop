# pixels: transforms

Pixels from the CPU surface ([API 2.7](../../../docs/api/02-styles.md#27-how-colours-are-drawn), [9.3](../../../docs/api/09-testing.md#93-dumps)): `transform`: part-pixel moves and a turn. Expected values were worked out apart, in Python.

| Case | Category | About |
|---|---|---|
| [values-rotate](values-rotate.kav) | values | rotate(45deg) turns a square about its centre: its centre stays, its corners' old places are empty. |
| [values-translate-fraction](values-translate-fraction.kav) | values | translate(10.5px, 5px) leaves the box's left and right edges half over a pixel, mixed half as light. |
