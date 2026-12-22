# pixels: clipping

Pixels from the CPU surface ([API 2.7](../../../docs/api/02-styles.md#27-how-colours-are-drawn), [9.3](../../../docs/api/09-testing.md#93-dumps)): `overflow: hidden` cutting a child. Expected values were worked out apart, in Python.

| Case | Category | About |
|---|---|---|
| [values-overflow-hidden](values-overflow-hidden.kav) | values | overflow: hidden cuts a wide child at its parent's padding box. |
