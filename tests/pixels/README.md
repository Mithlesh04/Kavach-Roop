# pixels

Exact pixels from the CPU surface, and the GPU surface's against them, read with `app.pixels()` and printed, so they run with every change, unlike the `visual` tier's whole pictures. Colours mix as light ([API 2.7](../../docs/api/02-styles.md#27-how-colours-are-drawn)), so a browser can't give these values: each was worked out apart, in Python.

| Item | Category | Cases | About |
|---|---|---|---|
| [opacity/](opacity/README.md) | area | 4 cases | `opacity` mixed as light, alone, over a colour and on a group |
| [gradients/](gradients/README.md) | area | 2 cases | `linear-gradient` through OKLab, and a hard stop |
| [shadows/](shadows/README.md) | area | 2 cases | `box-shadow` blurred and sharp |
| [transforms/](transforms/README.md) | area | 2 cases | `transform`: part-pixel moves and a turn |
| [text/](text/README.md) | area | 2 cases | the test font's letters on whole and half pixels |
| [clipping/](clipping/README.md) | area | 1 case | `overflow: hidden` cutting a child |
| [scale/](scale/README.md) | area | 1 case | a window drawn at a scale of 2 |
| [canvas/](canvas/README.md) | area | 1 case | a canvas's shapes, paths, lines, blocks and text |
| [svg/](svg/README.md) | area | 1 case | an SVG file's shapes, `currentcolor` and opacity |
| [pictures/](pictures/README.md) | area | 1 case | an `img`'s pixels, its opacity mixed as light |
| [surfaces/](surfaces/README.md) | area | 4 cases | the GPU surface draws what the CPU surface draws, and only the changed part is drawn again |
