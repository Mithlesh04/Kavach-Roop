# pixels: surfaces

The two surfaces ([design, section 4](../../../docs/design/rendering.md#4-pixels)) draw one picture: every scene is drawn by both, `app.pixels()` on the CPU and `app.gpu_pixels()` on the GPU ([API 9.3](../../../docs/api/09-testing.md#93-dumps)), and no part of a colour may differ by more than 2 of 255. It needs a GPU, real or the system's software one.

| Case | Category | About |
|---|---|---|
| [values-gpu-matches-cpu](values-gpu-matches-cpu.kav) | values | Round corners, every border style, gradients, shadows, a faded group, a turn, a round clip and text, at scales 1 and 2. |
