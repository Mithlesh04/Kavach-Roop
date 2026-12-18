# roop.behaviour.left-out

`hidden`, `display: none` and `visibility: hidden` leave an element and its children out of the accessibility tree, as on the web; `hidden_from_readers: true` (ARIA's `aria-hidden`) does too, and `img(alt: "")` is left out ([API 8.3](../../../docs/api/08-accessibility.md#83-what-is-left-out)). An image with `alt: ""` is in [names](../names/README.md); a hidden input in [roles](../roles/README.md).

| Case | Category | Check | About |
|---|---|---|---|
| [a11y-ways-to-hide.matrix.toml](a11y-ways-to-hide.matrix.toml) | a11y | positive, 32 combinations | four ways to hide × eight elements |
| [edges-visible-child-of-hidden](edges-visible-child-of-hidden.kav) | edges | positive | a `visibility: visible` child of a hidden parent stays |
