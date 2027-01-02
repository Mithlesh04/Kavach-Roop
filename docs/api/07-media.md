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

Video is in the package `roop_media`, as sound is (7.3):

```kavach
use roop_media.{video, Video}

const intro = embed("assets/intro.mp4")

fn clip() -> roop.Node uses Audio, Window {
    const on = use_state(false)
    div(children: [
        video(id: "intro", source: Video.bytes(intro), playing: on.get(), label: "Intro", style: css"width: 640px"),
        button(on_click: () => on.set(not on.get()), children: [text(if on.get() { "Pause" } else { "Play" })]),
        button(on_click: () => roop.seek("intro", 0.0), children: [text("Replay")]),
    ])
}
```

`video(id, source, playing = false, muted = false, looped = false, start = 0.0, on_end, on_error, on_time, label, class, style, title, hidden, on_click)` plays `source` while `playing` is `true`, in a box of the video's own size unless it is styled, its pictures placed by `object-fit` (`contain` at first). Its player is the one `audio` has: the same states, clock, `start` and `roop.seek` (7.3). It is a hook that `uses Audio, Window`: a decoder makes pictures on the GPU.

- `Video.bytes(b)` takes an MP4 file with H.264 or AV1 pictures and AAC-LC sound, read by `roop_media`'s own reader, which trusts no size in the file. A file is given as bytes, so the package needs no right to read files. A file that can't be read or played fails the player: `on_error` is called once with the reason, and nothing else.
- Pictures are decoded by Kavach's `std.video`, through the system's own decoders: Media Foundation on Windows, VA-API on Linux (H.264 only; it needs libva and the GPU's VA-API driver). On macOS, and on Linux without a decoder, `video` calls `on_error` with the reason Kavach gives, and the program goes on.
- The picture shown is the one of the player's place: a late one is skipped, and an early one waits. After a seek the decoder starts again from the key picture before the place. A new `source` keeps the old picture until the first new one is ready.
- The pictures are on the GPU. The CPU surface, `app.pixels()` in a test app, draws a video as a black box; `app.gpu_pixels()` draws its picture (9.3).
- The sound is decoded whole when the file loads. `muted` plays no sound; the clock goes on by the window's.
- A program that plays video its own way shows its pictures with `roop.video_frame(picture: roop.Image?, width: Int = 0, height: Int = 0, ...)`, the box `video` plays into, and `roop.Image.texture(name, width, height)`: a picture already on the GPU, one name for each picture. Its texture is given in the same render with `roop.give_texture(name, texture)`, which keeps it apart from the element, so an element holds no GPU memory and can be a module constant; the store lets it go once a render doesn't show it.

## 7.3 Sound

Sound and video are the package `roop_media`, in the folder `media/` of Roop's repository, so only a program that plays something gives `Audio` (Kavach spec 8.1):

```toml
[dependencies]
roop = { git = "https://github.com/Mithlesh04/Kavach-Roop", tag = "v0.2.0", can = ["Window", "Input", "Clock", "Clipboard"] }
roop_media = { git = "https://github.com/Mithlesh04/Kavach-Roop", dir = "media", tag = "v0.2.0", can = ["Audio", "Window", "Input", "Clock", "Clipboard"] }
```

```kavach
use roop_media.{audio, Track}

const song = embed("assets/song.ogg")

fn player() -> roop.Node uses Audio {
    const on = use_state(false)
    div(children: [
        audio(id: "song", source: Track.bytes(song), playing: on.get(), on_end: () => on.set(false)),
        button(on_click: () => on.set(not on.get()), children: [text(if on.get() { "Pause" } else { "Play" })]),
        button(on_click: () => roop.seek("song", 0.0), children: [text("From the start")]),
    ])
}
```

`audio(id, source, playing = false, muted = false, looped = false, start = 0.0, on_end, on_error, on_time)` plays `source` while `playing` is `true`, and shows nothing. It is a hook that `uses Audio`, so a component that calls it says `uses Audio` too, and in an `if` it takes a key, as a component does (4.2). `Track.bytes(b)` takes a WAV, Ogg, MP3, AAC or FLAC file, as Kavach's `std.audio` reads them.

| In state | `playing: true` | `playing: false` | `roop.seek(id, t)` | The end | Bytes that don't decode |
|---|---|---|---|---|---|
| Loading | Plays when ready | Waits when ready | Kept, done when ready | — | Failed |
| Ready | Playing | — | Goes to `t` | — | — |
| Playing | — | Ready, keeping its place | Goes on from `t` | `looped`: from `start`. Else Ended | — |
| Ended | Stays at the end | Stays | Playing or Ready, at `t` | — | — |
| Failed | — | — | Nothing | — | — |

- `roop.seek(id, seconds)` moves the player of the `audio` or `video` whose `id` is `id`, as `roop.focus` moves focus (5.4); a seek during a seek replaces it. `start` is where it begins, so a render doesn't move it again. Turning `playing` off and on at the end starts it over.
- `on_end` is called each time the end is reached, before a loop starts again; `on_error` once, with the reason; `on_time` about four times a second while it plays, with the time.
- **Its clock.** While sound plays, the player follows it. With no speaker, as under `kavach test`, muted, or when the sound ends first, it goes on by the window's clock, so it still reaches its end. `muted` stops the sound, not the clock.
- A new `source` starts again from Loading; an equal one changes nothing. A component that leaves the tree stops its player at once.
- Roop draws no play button: a program makes its own from buttons, which screen readers then know.

## 7.4 Fonts

A program's own fonts are given when the app opens: `roop.open(..., fonts: [roop.Font(family: "Brand", data: embed("fonts/brand.ttf"))])`. A sheet then names the family: `font-family: Brand, sans-serif`. `@font-face` is a `css-unsupported` error, as a sheet can't read files. Installed fonts are found by family name. A family that isn't found falls back as CSS says, through the next family in `font-family`, then the system's fallback for each character.

## 7.5 Canvas

`canvas(width: Int, height: Int, draw: fn(roop.Painter))` calls `draw` after each render that shows it, with a `Painter` for that frame, in the canvas's own pixels: `width` by `height`, stretched to its content box. Nothing stays from the last `draw`: each starts empty, so a canvas is sharp at every scale and can be tested as data.

```kavach
fn chart(p: roop.Painter) {
    p.rect(0.0, 0.0, 50.0, 80.0, color: roop.hex("#16a34a"), radius: 4.0)
    p.line(0.0, 90.0, 200.0, 90.0, color: roop.hex("#111827"), width: 2.0)
    p.within(move: (120.0, 40.0), rotate: 30.0, clip: roop.Rect(x: 0.0, y: 0.0, width: 40.0, height: 40.0), run: q => {
        q.path([(0.0, 0.0), (40.0, 0.0), (20.0, 30.0)], color: roop.hex("#dc2626"))
    })
}
```

| `Painter` method | Draws |
|---|---|
| `rect(x, y, width, height, color, radius = 0.0)` | A rectangle, its corners rounded by `radius` |
| `line(x1, y1, x2, y2, color, width = 1.0)` | A line `width` thick, its ends cut square |
| `path(points, color)` | The shape with these corners, filled (nonzero) |
| `text(value, x, y, color, size = 16.0)` | Text whose baseline starts at `x`, `y` |
| `image(source, x, y, width, height)` | A picture, as `img` draws it (7.1) |
| `within(run, move = (0, 0), scale = 1.0, rotate = 0.0, clip: Rect? = none)` | What `run` draws, moved, turned by `rotate` degrees clockwise, scaled, then cut to `clip` in that new space. A block, so nothing is left to undo after it |

- Paths and lines are filled into masks of their coverage, kept in the pictures' store by their shape and scale, so both surfaces draw the same smooth edges. A mask not used for 60 renders goes.
- At most 100,000 commands a canvas: past that, the rest is left out, with the warning `roop: canvas at <path> drew <n> commands; only the first 100000 are drawn`.
- Reading pixels back isn't offered: a program that makes its own pixels gives them to `img` with `Image.pixels`.
- `draw` may not write state (a panic, as in 4.3). A panic in `draw` is caught and printed as `roop: panic in draw at <path>: <message>`, and the program goes on (4.5). A canvas has no accessible content of its own: give it a `label` (8.2), and it is then an `img` with that name. A test app calls `draw` too, with a `Painter` that draws into the CPU renderer's picture (9.3, `app.pixels()`).

## 7.6 SVG

```kavach
const search = embed("assets/search.svg")

fn find_button() -> roop.Node {
    img(src: roop.Image.svg(search.text() ?? ""), alt: "Search", style: css"color: #2563eb")
}
```

- `roop.Image.svg(text)` shows an SVG file through `img`. It is drawn for its box at every size, so it is sharp, and `currentcolor` in it is the `img`'s `color`. Its own size is its `width` and `height`, else its `viewBox`'s, else 300 by 150; only the root tag is read for it.
- The file is read once, by the hash of its text, and drawn once for each size, scale and colour it is shown at, however often a component makes it.
- Drawn: `svg`, `g`, `path`, `rect`, `circle`, `ellipse`, `line`, `polyline`, `polygon`, `text` (in the test font, 3.4), `use`, `symbol` and `defs`; fill and stroke with their opacities, `fill-rule`, widths, caps, joins, the miter limit and dashes; `opacity`; `transform`, `viewBox` and `preserveAspectRatio`; linear and radial gradients with `gradientUnits`, `gradientTransform` and `spreadMethod`; `clipPath`; and `<style>` rules for a tag, a `.class` or an `#id`. Gradients mix through OKLab, as CSS gradients do in Roop (2.7).
- **A file is not trusted.** It is failed, as a broken picture is (7.1), when it is over 1 MB, nested over 32 deep, over 50,000 shapes with `use` filled in, holds a DOCTYPE (so no entity can be defined), `<script>`, `<foreignObject>` or an event attribute, links to anything outside the file, or has a `<style>` rule with another selector. The warning says which: `roop: image failed: <script> is refused in an SVG`.
- Left out with a warning, once, while the rest is drawn: `filter`, `mask`, `pattern`, `marker`, `image` and animation: `roop: SVG <filter> isn't drawn yet`.
- A radial gradient's focal point (`fx`, `fy`) is taken as its centre.

**Written in the program**, an SVG's parts are elements of their own, so they take state and handlers. The names live in the module `roop.svg`, because `text` already means something in `roop`:

```kavach
use roop.svg

fn done(on: Bool) -> roop.Node {
    svg.svg(view_box: "0 0 24 24", width: 24, height: 24, label: "Done", children: [
        svg.path(d: "M4 12 l5 5 L20 6", stroke: if on { "#16a34a" } else { "currentcolor" }, fill: "none", stroke_width: 2.0),
    ])
}
```

| `roop.svg` | Draws |
|---|---|
| `svg(children, view_box, width, height, label)` | The drawing, a box as `img` is |
| `g(children)` | A group |
| `path(d)`, `rect(x, y, width, height, rx)`, `circle(cx, cy, r)`, `ellipse(cx, cy, rx, ry)`, `line(x1, y1, x2, y2)`, `polyline(points)`, `polygon(points)` | The shapes |
| `text(value, x, y, font_size)` | Text whose baseline starts at `x`, `y` |

- Every part takes `transform`, `fill`, `stroke` (but `line`), `stroke_width`, `opacity`, `id`, `on_click` and `on_pointer`. A paint is written as in a file: `"#16a34a"`, `"currentcolor"`, `"none"`.
- The parts are drawn as a file is, by the same rules. A press goes to the part drawn under it, then up to the parts and the `svg` around it, as a click goes up through elements (5.1). In a test app, `Do.Click(target: "#left")` presses a part where its shape is.
- `label` names it for screen readers, as an `img` with that name; without one it is left out of their tree.

