# visual: text against Ahem

Text drawn by the CPU renderer in the Ahem font ([API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)), compared with a browser's screenshot of the same text in Ahem. Each Ahem glyph is a square, so the cases check where the edges fall and how a renderer smooths the ones that land inside a pixel, not the shapes of letters. Real fonts are outside this tier's first cases. The references are listed in the [group README](../README.md#references-needed).

| Case | Category | Check | About |
|---|---|---|---|
| [values-whole-pixels](values-whole-pixels.kav) | values | image | 16px glyphs on whole pixels |
| [values-13px](values-13px.kav) | values | image | 13px: the baseline off a whole pixel |
| [values-half-pixel](values-half-pixel.kav) | values | image | moved half a pixel right |
| [values-letter-spacing](values-letter-spacing.kav) | values | image | a quarter pixel more per glyph |
| [values-light-on-dark](values-light-on-dark.kav) | values | image | light on dark, with half-leading |
