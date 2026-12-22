# pixels: opacity

Pixels from the CPU surface ([API 2.7](../../../docs/api/02-styles.md#27-how-colours-are-drawn), [9.3](../../../docs/api/09-testing.md#93-dumps)): `opacity` mixed as light, alone, over a colour and on a group. Expected values were worked out apart, in Python.

| Case | Category | About |
|---|---|---|
| [values-black-half](values-black-half.kav) | values | Black at opacity 0.5 over white is 188, half the light, not 128. |
| [values-group](values-group.kav) | values | Opacity on a parent fades its two overlapping children as one picture: where they overlap, only the top one shows, at half. |
| [values-half](values-half.kav) | values | Blue #2563eb at opacity 0.5 over white mixes as light: 189 198 245, where mixing the numbers would give 146 177 245. |
| [values-over-colour](values-over-colour.kav) | values | Red at opacity 0.25 over a blue box mixes with the blue as light. |
