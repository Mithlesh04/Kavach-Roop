# roop.Font

A program's own fonts are given when the app opens: `roop.open(..., fonts: [roop.Font(family: "Brand", data: embed("fonts/brand.ttf"))])`, and a sheet names the family. `@font-face` is a `css-unsupported` error. A family that isn't found falls back as CSS says ([API 7.4](../../../docs/api/07-media.md#74-fonts)). Under a test app every font is Ahem ([API 3.4](../../../docs/api/03-layout-and-text.md#34-the-test-font)), so layout never depends on which family was found.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-family-falls-back](basic-family-falls-back.kav) | basic | positive | a missing family falls back; the computed list is kept |
| [misuse-font-face](misuse-font-face.kav) | misuse | negative | `@font-face` in a sheet |
| n/a | inputs | | a font given to `roop.open` changes only pixels: it needs the `visual` tier and a reference image |
| n/a | inputs | | a test app's `fonts:` needs font bytes; a made-up embedded path belongs to platform cases, and bytes made in code aren't a font |
