# roop.img

`img(src: roop.Image, alt: String, width: Int? = none, height: Int? = none)` shows a picture. `alt` is required, and `alt: ""` hides a decorating image from screen readers. Sizes follow HTML: with no `width` or `height` the picture's own size, with one the other keeps the ratio. Bytes that don't decode show nothing, take the size the attributes give, and print `roop: image failed: <reason>` once ([API 7.1](../../../docs/api/07-media.md#71-images)).

Core cases make their pictures in code with `std.image`'s `image.new` ([Kavach spec 14.29](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/14-standard-library/29-image.md)) and give them through `roop.Image.pixels`, one CSS pixel per image pixel. The cases that embed a file read it from [assets/](assets/), which `scripts/make-test-assets.py` makes and the runner copies into each case's project. Each sets `img { display: block }`, so the image's box doesn't depend on the line it would sit on.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-pixels-made-in-code](basic-pixels-made-in-code.kav) | basic | positive | a 40 × 20 picture is 40 × 20 |
| [basic-embedded-png](basic-embedded-png.kav) | basic | positive | an embedded 120 × 40 PNG through `roop.Image.bytes` |
| [attrs-sizes.cases.toml](attrs-sizes.cases.toml) | attrs | positive, 6 rows | width, height, both, neither, zero |
| [attrs-object-fit.cases.toml](attrs-object-fit.cases.toml) | attrs | positive, 5 rows | `object-fit` never changes the box |
| [a11y-alt-is-the-name](a11y-alt-is-the-name.kav) | a11y | positive | `alt` is the accessible name |
| [a11y-empty-alt-is-hidden](a11y-empty-alt-is-hidden.kav) | a11y | positive | `alt: ""` leaves it out of the tree |
| [fails-decode-warns-once](fails-decode-warns-once.kav) | fails | positive | one warning over two renders |
| [edges-failed-image-size.cases.toml](edges-failed-image-size.cases.toml) | edges | positive, 2 rows | a failed image is 0 × 0, or its attributes' size |
| [misuse-missing-alt](misuse-missing-alt.kav) | misuse | negative | no `alt` |
| [script-animated-gif-frames](script-animated-gif-frames.kav) | script | positive | `app.frame_of` after 0 ms and 150 ms of a three-frame GIF |
| [script-decoded-once](script-decoded-once.kav) | script | positive | 100 renders and two `img`s of one file decode it once (`app.decoded()`) |
| [script-jpeg-decoded-for-its-box](script-jpeg-decoded-for-its-box.kav) | script | positive | a JPEG decoded at its size on screen, again when it grows, not when it shrinks |
| [script-store-keeps-what-is-near](script-store-keeps-what-is-near.kav) | script | positive | only pictures near the window are decoded; over the limit the far ones go |
