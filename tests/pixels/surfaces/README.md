# pixels: surfaces

The two surfaces ([design, section 4](../../../docs/design/rendering.md#4-pixels)) draw one picture: every scene is drawn by both, `app.pixels()` on the CPU and `app.gpu_pixels()` on the GPU ([API 9.3](../../../docs/api/09-testing.md#93-dumps)), and no part of a colour may differ by more than 2 of 255. Each picture after the first is drawn from the last one, only where the scene changed; the same picture drawn whole is the check (design, section 8, test 4). They need a GPU, real or the system's software one.

| Case | Category | About |
|---|---|---|
| [values-changed-part](values-changed-part.kav) | values | A picture drawn from the last one, only where the scene changed, equals one drawn whole, on both surfaces. |
| [values-pictures-gpu-matches-cpu](values-pictures-gpu-matches-cpu.kav) | values | Pictures at their own size, smaller, larger, with `object-fit` and `object-position`, turned and faded, with see-through parts. |
| [values-svg-gpu-matches-cpu](values-svg-gpu-matches-cpu.kav) | values | An SVG file of every part Roop draws: gradients, a clip path, even-odd, curves, arcs, dashes, joins and caps, transforms, `use`, a nested `svg`, `<style>` and text. Its file is [assets/everything.svg](assets/everything.svg). |
| [values-gpu-matches-cpu](values-gpu-matches-cpu.kav) | values | Round corners, every border style, gradients, shadows, a faded group, a turn, a round clip and text, at scales 1 and 2. |
