# roop.canvas

`canvas(width, height, draw: fn(roop.Painter))` calls `draw` after each render that shows it, with a `Painter` for that frame. `draw` may not write state: a write is a panic, caught and printed as `roop: panic in draw at <path>: <message>`, and the program goes on. A canvas has no accessible content of its own: with a `label` it is an `img` with that name ([API 7.5](../../../docs/api/07-media.md#75-canvas)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-draw-after-each-render](basic-draw-after-each-render.kav) | basic | positive | one draw per render |
| [a11y-labelled-canvas-is-an-img](a11y-labelled-canvas-is-an-img.kav) | a11y | positive | a labelled canvas is `img` with the label as its name |
| [fails-draw-writes-state](fails-draw-writes-state.kav) | fails | positive, stderr | a state write in `draw` panics; the panic is printed and the program goes on |
| [misuse-draw-takes-a-painter](misuse-draw-takes-a-painter.kav) | misuse | negative | `draw` takes the `Painter` |
| [edges-most-commands](edges-most-commands.kav) | edges | positive | past 100,000 commands the rest is left out, with a warning; slow until Kavach's `Shared.update` stops copying the list |
| n/a | values | | the shapes' pixels are in [pixels/canvas](../../pixels/canvas/README.md) |
