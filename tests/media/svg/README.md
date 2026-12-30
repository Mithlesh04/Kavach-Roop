# roop.Image.svg

`roop.Image.svg(text)` shows an SVG file through `img`, and `roop.svg` writes one in the program ([API 7.6](../../../docs/api/07-media.md#76-svg)). A file is not trusted, so some of what it may hold is refused: the file is then failed, as a broken picture is, and the warning says why. Its pixels are in [pixels/svg](../../pixels/svg/README.md) and [pixels/surfaces](../../pixels/surfaces/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-size-from-viewbox](basic-size-from-viewbox.kav) | basic | positive | its own size from `viewBox`, and a `width` alone keeping the ratio |
| [fails-script-refused](fails-script-refused.kav) | fails | stderr | `<script>` |
| [fails-event-attribute](fails-event-attribute.kav) | fails | stderr | an event attribute, `onload` |
| [fails-outside-link](fails-outside-link.kav) | fails | stderr | a link to another file or the network |
| [fails-doctype-refused](fails-doctype-refused.kav) | fails | stderr | a DOCTYPE, so no entity can be defined |
| [fails-use-grows](fails-use-grows.kav) | fails | stderr | `use` inside `use`, past 50,000 shapes, refused before drawing |
| [edges-filter-not-drawn-yet](edges-filter-not-drawn-yet.kav) | edges | stderr | `<filter>` left out with a warning, the rest drawn |
| [events-click-a-part](events-click-a-part.kav) | events | positive | `roop.svg`: a press goes to the part under it, then up; parts take state |
