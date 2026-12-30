# 7. Media

## 7.1 Images

```kavach
const logo = embed("assets/logo.png")      // Bytes, read while compiling (Kavach spec 10.16)

fn header() -> roop.Node {
    img(src: roop.Image.bytes(logo), alt: "Shop logo", width: 120)
}
```

- `img(src: roop.Image, alt: String, width: Int? = none, height: Int? = none)`. `alt` is required: an image without one is a `arguments` compile error. Write `alt: ""` for an image that only decorates, which hides it from screen readers (8.3).
- `roop.Image.bytes(b)` decodes PNG, JPEG, GIF and WebP through Kavach's `std.image`, with its size limits. It reads only the file's header, for its size, so the page doesn't jump when the picture arrives. The picture is decoded once and kept by its content, however often a component makes it: in a window by the app's worker, on a thread of its own, and in a test app at once. Until it is decoded it shows nothing. A JPEG is decoded at about its size on screen, at 1/2, 1/4 or 1/8, and again when its box grows past that; the old picture stays until the new one is ready. Other files are decoded whole, up to 64 million pixels.
- Only pictures in the window, or within one window's size of it, are decoded. When the store's pictures take more than 256 MB, the far ones are let go, the longest unused first, and decoded again when they come near. A file that doesn't decode shows nothing, takes the size its attributes give (0 × 0 when none), and prints `roop: image failed: <reason>` on standard error once, where `<reason>` is the message of `std.image`'s error.
- `roop.Image.pixels(image)` takes a `std.image` `Image` the program made.
- Sizes as HTML says: with no `width` or `height`, the picture's own size; with one, the other keeps the ratio. `object-fit` and `object-position` work as CSS says.
- It is drawn as light (2.7), from a halved copy when it is drawn smaller than its own size, and clipped to its content box, round corners too. A side over 8,192 pixels is halved until it fits.
- An animated GIF or WebP plays its frames by their durations, on the window's clock, and shows its first frame while a person asks for less motion. `app.frame_of(target) -> Int` in a test app gives the index of the frame an `img` shows.

## 7.2 Video

`video(source: roop.Video, playing: Bool = false, muted: Bool = false, looped: Bool = false, at: Float? = none, on_time: (fn(Float))? = none, on_end: (fn())? = none)`

- `roop.Video.file(path)` needs `Fs`; `roop.Video.bytes(b)` doesn't. Decoding goes through each system's media framework (a maintainer's choice, 2026-12-08), so the formats are what the system plays. A file it can't play shows a black box and calls nothing.
- The element is controlled: it plays while `playing` is `true`. Setting `at` seeks to that second. `on_time` is called about four times a second with the time played.
- The screen stays awake while a video plays (Kavach's `app.keep_awake`).

## 7.3 Sound

Sound isn't an element. A handler or an effect calls Kavach's `std.audio` (MP3, AAC, FLAC, WAV and Ogg, with seeking).

## 7.4 Fonts

A program's own fonts are given when the app opens: `roop.open(..., fonts: [roop.Font(family: "Brand", data: embed("fonts/brand.ttf"))])`. A sheet then names the family: `font-family: Brand, sans-serif`. `@font-face` is a `css-unsupported` error, as a sheet can't read files. Installed fonts are found by family name. A family that isn't found falls back as CSS says, through the next family in `font-family`, then the system's fallback for each character.

## 7.5 Canvas

`canvas(width: Int, height: Int, draw: fn(roop.Painter))` calls `draw` after each render that shows it, with a `Painter` for that frame: rectangles, rounded rectangles, paths, lines, text, images, clips and transforms, in CSS pixels. `draw` may not write state (a panic, as in 4.3). A panic in `draw` is caught and printed as `roop: panic in draw at <path>: <message>`, and the program goes on (4.5). A canvas has no accessible content of its own: give it a `label` (8.2), and it is then an `img` with that name. A test app calls `draw` too, with a `Painter` that draws into the CPU renderer's picture (9.3, `app.pixels()`).
