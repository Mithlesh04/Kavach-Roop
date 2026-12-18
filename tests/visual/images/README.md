# visual: images and object-fit

An `img` whose picture is a 40 x 20 swatch of one colour, made with `std.image`'s `image.new` and given through `roop.Image.pixels` ([API 7.1](../../../docs/api/07-media.md#71-images)), in a 100 x 80 box with a yellow background. Each `object-fit` value places it differently; `object-position` moves it. A picture of one colour keeps the edges sharp, so the cases check the size and place, not how a renderer smooths a scaled picture. The references are listed in the [group README](../README.md#references-needed).

| Case | Category | Check | About |
|---|---|---|---|
| [values-fill](values-fill.kav) | values | image | stretched to 100 x 80 |
| [values-contain](values-contain.kav) | values | image | 100 x 50, centred |
| [values-cover](values-cover.kav) | values | image | 160 x 80, clipped |
| [values-none](values-none.kav) | values | image | 40 x 20, centred |
| [values-scale-down](values-scale-down.kav) | values | image | as `none` for a small picture |
| [values-position](values-position.kav) | values | image | `contain` with `left top` |
