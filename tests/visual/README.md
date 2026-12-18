# visual

The visual tier: pixels from the CPU renderer (`app.pixels()`, [API 9.3](../../docs/api/09-testing.md#93-dumps)) against the web oracle's screenshots of the same page. Each case has `Tier: visual` and `// expect image: refs/<name>.png ±2`: no channel of any pixel may differ by more than 2. The path is relative to the case's folder, so `borders/values-solid.kav` reads `borders/refs/borders-solid.png`. These cases run nightly ([scale.md](../scale.md#5-tiers-what-runs-when)).

Every case draws a 200 x 120 window filled by one frame, so no pixel depends on the window's own background, which the API doesn't name:

```html
<div style="width: 200px; height: 120px; padding: 20px; box-sizing: border-box; background-color: #ffffff">
  <!-- the case's element; some cases change the frame's padding -->
</div>
```

| Item | Category | Cases | About |
|---|---|---|---|
| [borders/](borders/README.md) | area | 7 cases | solid, dashed, four colours, radii, elliptical, circle |
| [shadows/](shadows/README.md) | area | 5 cases | offset, blur, spread, inset, rounded |
| [gradients/](gradients/README.md) | area | 5 cases | linear by side and by angle, three stops, a hard stop, radial |
| [opacity/](opacity/README.md) | area | 4 cases | half, group opacity, over colour, text |
| [transforms/](transforms/README.md) | area | 5 cases | part-pixel translate, rotate, scale, skew, origin |
| [text/](text/README.md) | area | 5 cases | Ahem on whole and part pixels, 13px, letter spacing, light on dark |
| [images/](images/README.md) | area | 6 cases | `object-fit` five ways, `object-position` |

## References needed

No reference image exists yet: each comes from the web oracle, rendering the page of [API 3.1](../../docs/api/03-layout-and-text.md#31-the-rule) at 200 x 120 with the Ahem font, the frame above and the HTML below inside it. Each case's own `css"…"` text is the style written here. Two browsers render each one; where they differ by more than the tolerance, the case goes to the oracle's disputes list.

| Reference | Case | Inside the frame |
|---|---|---|
| `borders/refs/borders-solid.png` | [values-solid](borders/values-solid.kav) | `<div style="width: 80px; height: 40px; border: 4px solid #2563eb">` |
| `borders/refs/borders-dashed.png` | [values-dashed](borders/values-dashed.kav) | `<div style="width: 80px; height: 40px; border: 4px dashed #2563eb">` |
| `borders/refs/borders-four-colours.png` | [values-four-colours](borders/values-four-colours.kav) | `<div style="width: 80px; height: 40px; border-style: solid; border-width: 10px; border-color: #dc2626 #16a34a #2563eb #f59e0b">` |
| `borders/refs/borders-radius.png` | [values-radius](borders/values-radius.kav) | `<div style="width: 100px; height: 60px; border-radius: 12px; background-color: #2563eb">` |
| `borders/refs/borders-radius-with-border.png` | [values-radius-with-border](borders/values-radius-with-border.kav) | `<div style="width: 100px; height: 60px; border: 3px solid #0f172a; border-radius: 12px; background-color: #bfdbfe">` |
| `borders/refs/borders-elliptical.png` | [values-elliptical](borders/values-elliptical.kav) | `<div style="width: 120px; height: 70px; border-radius: 40px / 20px; background-color: #16a34a">` |
| `borders/refs/borders-circle.png` | [values-circle](borders/values-circle.kav) | `<div style="width: 60px; height: 60px; border-radius: 50%; background-color: #dc2626">` |
| `shadows/refs/shadows-offset.png` | [values-offset](shadows/values-offset.kav) | `<div style="width: 100px; height: 50px; background-color: #bfdbfe; box-shadow: 6px 6px 0 #0f172a">` |
| `shadows/refs/shadows-blur.png` | [values-blur](shadows/values-blur.kav) | frame padding 30px; `<div style="width: 100px; height: 50px; background-color: #bfdbfe; box-shadow: 0 4px 12px rgba(15, 23, 42, 0.4)">` |
| `shadows/refs/shadows-spread.png` | [values-spread](shadows/values-spread.kav) | `<div style="width: 100px; height: 50px; background-color: #2563eb; box-shadow: 0 0 0 4px #93c5fd">` |
| `shadows/refs/shadows-inset.png` | [values-inset](shadows/values-inset.kav) | `<div style="width: 100px; height: 50px; background-color: #bfdbfe; box-shadow: inset 0 0 0 6px #2563eb">` |
| `shadows/refs/shadows-rounded.png` | [values-rounded](shadows/values-rounded.kav) | frame padding 30px; `<div style="width: 100px; height: 50px; border-radius: 12px; background-color: #ffffff; box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3)">` |
| `gradients/refs/gradients-to-right.png` | [values-to-right](gradients/values-to-right.kav) | `<div style="width: 160px; height: 80px; background-image: linear-gradient(to right, #2563eb, #dc2626)">` |
| `gradients/refs/gradients-angle.png` | [values-angle](gradients/values-angle.kav) | `<div style="width: 160px; height: 80px; background-image: linear-gradient(45deg, #16a34a, #facc15)">` |
| `gradients/refs/gradients-three-stops.png` | [values-three-stops](gradients/values-three-stops.kav) | `<div style="width: 160px; height: 80px; background-image: linear-gradient(to bottom, #0f172a, #2563eb 50%, #bfdbfe)">` |
| `gradients/refs/gradients-hard-stop.png` | [values-hard-stop](gradients/values-hard-stop.kav) | `<div style="width: 160px; height: 80px; background-image: linear-gradient(to right, #dc2626 50%, #2563eb 50%)">` |
| `gradients/refs/gradients-radial.png` | [values-radial](gradients/values-radial.kav) | `<div style="width: 160px; height: 80px; background-image: radial-gradient(circle, #facc15, #dc2626)">` |
| `opacity/refs/opacity-half.png` | [values-half](opacity/values-half.kav) | `<div style="width: 100px; height: 60px; background-color: #2563eb; opacity: 0.5">` |
| `opacity/refs/opacity-group.png` | [values-group](opacity/values-group.kav) | `<div style="opacity: 0.5"><div style="width: 80px; height: 40px; background-color: #2563eb"></div><div style="width: 80px; height: 40px; margin-top: -20px; margin-left: 40px; background-color: #dc2626"></div></div>` |
| `opacity/refs/opacity-over-colour.png` | [values-over-colour](opacity/values-over-colour.kav) | `<div style="width: 160px; height: 80px; padding: 20px; box-sizing: border-box; background-color: #2563eb"><div style="width: 80px; height: 40px; background-color: #dc2626; opacity: 0.25"></div></div>` |
| `opacity/refs/opacity-text.png` | [values-text](opacity/values-text.kav) | `<div style="color: #0f172a; opacity: 0.6">PAID</div>` |
| `transforms/refs/transforms-translate-fraction.png` | [values-translate-fraction](transforms/values-translate-fraction.kav) | `<div style="width: 60px; height: 30px; background-color: #2563eb; transform: translate(10.5px, 5.25px)">` |
| `transforms/refs/transforms-rotate.png` | [values-rotate](transforms/values-rotate.kav) | frame padding 30px; `<div style="width: 40px; height: 40px; background-color: #16a34a; transform: rotate(45deg)">` |
| `transforms/refs/transforms-scale.png` | [values-scale](transforms/values-scale.kav) | frame padding 30px; `<div style="width: 40px; height: 20px; border: 2px solid #0f172a; background-color: #facc15; transform: scale(1.5)"></div><div style="width: 40px; height: 20px; background-color: #2563eb"></div>` |
| `transforms/refs/transforms-skew.png` | [values-skew](transforms/values-skew.kav) | frame padding 30px; `<div style="width: 80px; height: 40px; background-color: #dc2626; transform: skewX(20deg)">` |
| `transforms/refs/transforms-origin.png` | [values-origin](transforms/values-origin.kav) | frame padding 20px 40px; `<div style="width: 80px; height: 30px; background-color: #2563eb; transform: rotate(30deg); transform-origin: top left">` |
| `text/refs/text-whole-pixels.png` | [values-whole-pixels](text/values-whole-pixels.kav) | `<div style="color: #0f172a">AB CD</div>` |
| `text/refs/text-13px.png` | [values-13px](text/values-13px.kav) | `<div style="color: #0f172a; font-size: 13px">AB CD</div>` |
| `text/refs/text-half-pixel.png` | [values-half-pixel](text/values-half-pixel.kav) | `<div style="color: #0f172a; padding-left: 0.5px">AB CD</div>` |
| `text/refs/text-letter-spacing.png` | [values-letter-spacing](text/values-letter-spacing.kav) | `<div style="color: #0f172a; letter-spacing: 0.25px">ABCDEFGH</div>` |
| `text/refs/text-light-on-dark.png` | [values-light-on-dark](text/values-light-on-dark.kav) | `<div style="color: #f8fafc; background-color: #0f172a; font-size: 20px; line-height: 28px">SAVE</div>` |
| `images/refs/images-fill.png` | [values-fill](images/values-fill.kav) | `<img alt="Blue swatch" src="swatch.png" style="display: block; width: 100px; height: 80px; background-color: #fde68a; object-fit: fill">` |
| `images/refs/images-contain.png` | [values-contain](images/values-contain.kav) | as above, `object-fit: contain` |
| `images/refs/images-cover.png` | [values-cover](images/values-cover.kav) | as above, `object-fit: cover` |
| `images/refs/images-none.png` | [values-none](images/values-none.kav) | as above, `object-fit: none` |
| `images/refs/images-scale-down.png` | [values-scale-down](images/values-scale-down.kav) | as above, `object-fit: scale-down` |
| `images/refs/images-position.png` | [values-position](images/values-position.kav) | as above, `object-fit: contain; object-position: left top` |

`swatch.png` is a 40 x 20 PNG whose every pixel is `rgb(37, 99, 235)`, fully opaque: the picture the image cases build with `image.new`.
