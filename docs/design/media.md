# Pictures, canvas, SVG, video and other elements

**Status: approved by a maintainer (2026-12-19), with every answer proposed at its end. Built so far: images (section 1), canvas (section 2), SVG (section 3), sound and video (section 4), see the end.** How each works inside the design of [rendering.md](rendering.md). The API today is [07-media.md](../api/07-media.md); changes to it are marked **changes the API**.

All of them are *content*: a box whose inside Roop draws itself. Each has a natural size, paints into the scene, and says when it needs another picture. Everything else (margins, borders, round corners, clicks, transforms, opacity) works on them as on a `div`, because the box is one.

| Element | Kavach allows it on | Waits for |
|---|---|---|
| `img` | Every system | — |
| `canvas` | Every system | — |
| `svg` | Every system | Roop's path filling |
| `audio` | Every system | — |
| `video` | Windows; Linux through VA-API (H.264) | A decoder for macOS in Kavach; a run on a Linux machine with a VA-API driver |

## 1. Images

```kavach
<img src={roop.Image.bytes(logo)} alt="Shop logo" width={120} />
```

**States:** waiting → shown, or → failed. Shown → waiting only for a larger copy or a new `src`, and the old picture stays until the new one is ready.

- **Decoded once.** `Image.bytes(b)` only keeps the bytes. Programs write it inside a component, so it runs at every render; decoding there, as my first version does, would decode a photo at each key press. The store finds a picture by a hash of its bytes and the size it was decoded for, then compares the bytes, so two files with the same hash are never mixed up.
- **Decoded by the worker** ([rendering.md](rendering.md#work-in-the-background)), so a large photo doesn't freeze the window. A test app waits for it, so results don't depend on speed.
- **No jump when it arrives.** Its size comes from the file's header. Kavach has no call for that yet, so until then `width` and `height` are used, and without them small files are decoded at once.
- **Decoded for its box.** Kavach decodes a JPEG smaller, but a PNG, GIF or WebP only whole. So a JPEG may be large: it is decoded to about its box's size, and again when the box grows much. The others are decoded whole, up to 64 million pixels, and halved until they fit.
- **No side over 8,192 pixels** reaches the GPU, the most a texture takes.
- **Only what is near the window is kept** (rendering.md, section 5), so a list of 500 photos stays within the store's limit.
- **Failed** shows an empty box of the size its attributes give, warns once, and keeps its `alt` for screen readers.
- **Animated** files change picture by the window's clock, stop while the window is minimised, and show only their first picture when a person asked for less motion.
- Smaller than its own size, it is drawn from a halved copy, so it doesn't flicker.

## 2. Canvas

```kavach
<canvas width={200} height={100} label="Sales" draw={p => p.rect(0.0, 0.0, 50.0, 80.0, color: green)} />
```

**It differs from HTML's canvas in one way: nothing stays from the last `draw`.** Each call starts empty and records commands; Roop then draws them.

- So it is sharp at every scale, can be drawn again after the GPU is lost, and can be tested as data.
- `draw` runs after each render that shows the canvas. When only an animation around it runs, its commands are used again and `draw` isn't called.
- For motion of its own, a component uses `use_frame` and a state.
- `save` and `restore` don't exist. `p.within(move: …, scale: …, rotate: …, clip: …, run: q => …)` takes a block, so a forgotten `restore` can't happen. **Changes the API.**
- At most 100,000 commands a canvas; past that, a warning, and the rest is left out.
- Reading pixels back isn't offered. A program that makes its own pixels gives them to `img` with `Image.pixels`.
- 3D and games draw into a Kavach `gpu.canvas`, shown with `Image.canvas(c)`: later.

## 3. SVG

Two uses, two ways:

**A file, such as an icon:** `<img src={roop.Image.svg(text)} alt="Search" />`. It is sharp at any size, and `currentcolor` takes the element's `color`.

**Written in the program,** so parts can have state, styles and handlers:

```kavach
use roop.svg

<svg.svg view_box="0 0 24 24" width={24} height={24} label="Done">
    <svg.path d="M4 12 l5 5 L20 6" stroke="currentcolor" fill="none" stroke_width={2} />
</svg.svg>
```

The names live in the module `roop.svg`, because `text`, `a` and `style` already mean something in `roop`.

| Taken | Refused, with a message |
|---|---|
| `svg`, `g`, `path`, `rect`, `circle`, `ellipse`, `line`, `polyline`, `polygon`, `text` | `script`, `foreignObject`, event attributes |
| Fill, stroke, width, caps, joins, dashes, opacity | Links to other files or the network |
| `transform`, `viewBox`, `preserveAspectRatio` | `filter`, `mask`, `pattern`, animation: later |
| Linear and radial gradients, `clipPath`, `defs`, `use` | `<style>` with more than simple selectors |

**A file is not trusted.** An SVG can be made to grow without end by `use` inside `use`. So: at most 50,000 shapes after every `use` is filled in, 32 levels deep, 1 MB of text, no outside references at all, and no entities. A file past a limit is *failed*, as a broken picture is.

A path written in the program is checked while compiling when it is a `"…"` literal, as `css"…"` is.

## 4. Sound and video

```kavach
<audio source={Audio.bytes(song)} playing={on.get()} on_end={next} />
<video source={Video.bytes(intro)} playing={on.get()} label="Intro" />
```

Both use one player, so they behave alike. `audio` is new and shows nothing. They are the package `roop-media`, so only programs that play something give it `Audio`.

| In state | `playing: true` | `playing: false` | `seek(t)` | The end | A broken packet |
|---|---|---|---|---|---|
| Loading | Plays when ready | Waits when ready | Kept, done when ready | — | Failed |
| Ready | Playing | — | Shows `t` | — | Failed |
| Playing | — | Ready | Goes on from `t` | `looped`: from `start`. Else Ended | Failed |
| Ended | Stays at the end | Stays | Playing or Ready, at `t` | — | — |
| Failed | — | — | Nothing | — | — |

- A Replay button calls `roop.seek("intro", 0.0)`. Turning `playing` off and on again at the end starts over too.
- `on_end` is called each time the end is reached, before a loop starts again. `on_error` is called once.
- A new `source` goes to Loading from every state. An equal one changes nothing.
- A seek during a seek replaces it.

**Time**
- **The player has its own clock.** While sound plays, it follows the sound, because ears notice a jump and eyes don't. When the sound is shorter than the pictures, is missing, or no speaker is there, it goes on by the window's clock. So a video without a speaker plays silently, to its end.
- Kavach's voice can't pause, so a pause stops it and keeps the place. Going on plays from there.
- A picture that is late is skipped. One that is early waits.
- After the computer slept, playing goes on from where it was.
- A lost GPU is not a failure: the player starts its decoder again and returns to its place.

**Seeking. Changes the API.** Today `at={12.0}` seeks. But `at` is given again at every render, so a program that redraws would jump back to second 12 each time. And asking for the same second twice would do nothing. So `at` goes, `start={12.0}` says where to begin, and a handler calls `roop.seek("intro", 12.0)`, as `roop.focus("name")` moves focus. A seek during a seek replaces it.

**Other rules**
- A component that leaves the tree stops its player at once.
- The same element in the next render keeps its player. A new `source` starts a new one, and the old picture stays until the first new one is ready, so there is no black flash.
- Moving it to another place in the tree makes a new player, also with the same `key`, since a key counts only at its place (API 4.6). A program that shows one video small, then large, changes its style instead.
- The screen stays awake while any video plays in a window that is shown. Roop counts them, as Kavach doesn't.
- `muted` stops the sound, not its clock.
- Roop draws no play button. The program makes its own from buttons, which screen readers then know.

**Where it lives.** `roop-media` offers a small interface, `PacketReader`: what streams there are, the next packet, and go to a time. `kavach-mp4` fills it in, and a WebM reader can too, so a new format changes neither Roop nor the player. Files are given as bytes or as a reader the program opened, so the package needs no right to read files.

**What is true today (2026-12-30):** Kavach decodes H.264 and AV1 on Windows, and AAC packets everywhere; `roop_media` reads MP4 itself. On a system without a decoder, `video` is *failed*, with the reason Kavach gives, and everything else works.

## 5. Every other element

| Element | Now | Plan |
|---|---|---|
| Text, lists, forms, links, `details`, `dialog` | In | Keep |
| `table`, `tr`, `th`, `td` and the rest | Refused | **Next.** Screen readers need real tables, and web developers use them often. Laid out by CSS's table rules |
| `picture`, `srcset` | No | Not needed: a program picks the image itself, and large ones are decoded smaller |
| `input` for date, time, colour and file | Refused | Date and colour as components made of Roop's own elements; files through `std.app`'s dialog |
| `iframe`, `embed`, `object`, `script` | Refused | Never. They need a browser inside, and bring its risks |
| `style`, `link`, `meta`, `head` | Refused | Never: `sheet` and `roop.open` do this |
| `marquee`, `font`, `center` and other old ones | Refused | Never |

A name that isn't an element is a compile error, since an element is a function.

## 6. Loopholes and what closes them

| Loophole | Closed by | Test |
|---|---|---|
| A photo decoded at every render | The store, by content | Decodes counted over 100 renders |
| Two files with one hash show the wrong picture | Bytes are compared too | A store with a hash that always collides |
| A picture arrives after its element left | Its result goes to the store, not to the element | Leave while decoding |
| A small file that unpacks to gigabytes | Size read from the header first | Made-up headers |
| SVG `use` that grows without end | A count of shapes, checked while filling in | The known "billion laughs" file |
| SVG or a sheet that calls the network | Roop never asks for `Net` | `kavach audit` lists what it may use |
| A video jumps back at each render | `start` and `roop.seek` | 100 renders while playing |
| `on_end` called twice | One arrow, one call | Loop, seek at the end, end while leaving |
| Sound goes on after the window closed | The player ends with its element | Close in each state |
| A `draw` that paints outside its box | Its commands are clipped to the box | Commands far outside |
| A canvas with a `NaN` size | Numbers are made finite in the scene | Every number of every command |
| An animated GIF of 10,000 pictures | All its pictures together count against the limit; past it, the first is shown | A long file |

## Settled by a maintainer (2026-12-19)

| # | Question | Answer |
|---|---|---|
| 1 | Seeking by `roop.seek`, not `at` | Yes |
| 2 | Canvas transforms take a block, not `save` and `restore` | Yes |
| 3 | SVG names in their own module | Yes |
| 4 | `audio` as an element | Yes; calling `std.audio` from a handler stays possible |
| 5 | Tables come next after the first release | Yes |
| 6 | Video waits for Kavach and an MP4 package | Yes; the player's rules are built and tested with sound first |

**Asked of Kavach:** a picture's size from its header; decoding single AAC packets; `std.video` on Linux and macOS; a font's outlines, for large or outlined text in SVG.

## Built so far

**2026-12-30: images** (section 1). `src/pictures.kav` is the store: a picture is kept by a hash of its file (or of the pixels a program made), decoded once, and kept as light multiplied by opacity, 16 bits a part, with copies halved down to one pixel. `Image.bytes` reads only the header, for the size. A window's worker decodes on a thread of its own (`spawn thread`), and a test app at once. The scene has the command `Picture`; both surfaces draw it, the GPU from a 16-bit texture of the copy nearest its size, and `object-fit`, `object-position` and the content box's round corners work. Animated pictures change frame by the window's clock and show the first while a person asks for less motion. Cases: `tests/pixels/pictures/`, `tests/pixels/surfaces/values-pictures-gpu-matches-cpu.kav`, `tests/media/img/script-decoded-once.kav` (`app.decoded()`), and the embedded PNG and GIF, now with their files.

Since 2026-12-30 too: a JPEG is decoded at about its size on screen and again when it grows past that (`script-jpeg-decoded-for-its-box`); other files are decoded whole up to 64 million pixels, and halved to fit the GPU; only pictures near the window are decoded, and over the store's limit the far ones go, the longest unused first (`script-store-keeps-what-is-near`); two pictures whose hashes meet are told apart by their bytes. A picture over 16 million pixels is not in a case: decoding one under `kavach run` takes minutes.

**2026-12-30: canvas** (section 2). `Painter.within` takes a block, and `clip` and `unclip` are gone. `src/canvas_scene.kav` turns what `draw` recorded into scene commands: boxes, text and pictures as they are, a `within` block as a layer, and paths and lines as coverage masks, filled on the CPU after Raph Levien's font-rs, kept in the store by shape, colour and scale, and drawn as pictures. The GPU reads a picture's four nearest pixels exactly and blends them as the CPU does, since its own blending rounds its weights. At most 100,000 commands. Cases: `tests/pixels/canvas/values-shapes.kav`, a canvas in `tests/pixels/surfaces/values-pictures-gpu-matches-cpu.kav`, and `tests/media/canvas/edges-most-commands.kav`, which runs in time from Kavach 1.2.0, where `Shared.update` stopped copying the whole list at each call (reported 2026-12-30).

Not yet: 3D and games in a Kavach `gpu.canvas` (`Image.canvas`), later as planned.

**2026-12-30: SVG files** (section 3). `src/svg_xml.kav` reads the file, refusing a DOCTYPE, over 1 MB and over 32 deep; `src/svg_draw.kav` checks what a file may hold, counts its shapes with `use` filled in before drawing, and draws each shape's fill and stroke as masks in device pixels (`src/fill_cover.kav`, shared with canvas), painted with colours or gradients and cut by clip paths; `src/svg_path.kav` and `src/svg_stroke.kav` turn paths and strokes into shapes, and `src/svg_style.kav` reads attributes, `<style>` rules and `style`. The file is read once by its hash and drawn once for each size, scale and colour. Cases: `tests/media/svg/`, `tests/pixels/svg/`, and `tests/pixels/surfaces/values-svg-gpu-matches-cpu.kav`.

**2026-12-30: SVG written in the program** (`src/svg.kav`, `roop.svg`). Its parts are elements, written out as an SVG file numbered by part, and drawn by the same code; each mask knows its part, so a press is given to the part under it (`pointer.under`) and goes up from there. Case: `tests/media/svg/events-click-a-part.kav`.

Not yet: CSS style sheets on a part (a part takes its paint as attributes, not from `fill` or `stroke` in a sheet, which Roop's CSS doesn't have); a path literal checked while compiling; gradients and clip paths written in the program; a radial gradient's focal point.

**2026-12-30: sound** (section 4). The package `roop_media`, in the folder `media/`, its name written with `_` as Kavach's names are. `audio` is a hook built on Roop's hooks; the player's states and clock are as the table says, and `roop.seek` keeps a request that the player takes (`roop.take_seek`), so Roop's core knows nothing of players. Its source is `Track.bytes`, not `Audio.bytes`: `Audio` is Kavach's capability. Cases: `tests/media/audio/`, as `test` blocks, so no case plays a sound.

Not yet: sound and the window's clock kept together after the computer slept.

**2026-12-30: video** (section 4). `audio` and `video` share `media/src/player.kav`. `video` reads an MP4 file with `media/src/mp4.kav`, which keeps every box inside its parent and every packet inside the file, and fills in `PacketReader` (`media/src/packets.kav`); it is a module of `roop_media` for now, not the package `kavach-mp4`, so Roop's repository needs no other. The file is read and its AAC sound decoded whole on a task; pictures are decoded on the window's thread, a little ahead of the clock, and from the key packet before the place after a jump. Roop's core gives `roop.video_frame`, the box, and `roop.Image.texture` with `roop.give_texture`, a picture already on the GPU, given to the app apart from the element, which can then still be a module constant: the GPU surface draws it as any picture, and the CPU surface as a black box. `muted` plays no sound, so the clock follows the window's. Cases: `tests/media/video/`, with a clip `scripts/make-test-video.py` writes by hand. Changed from section 4: `Video.file` is gone, as files are given as bytes.

Kavach 1.1.0's decoder on Windows holds about 18 pictures before it gives the first (reported 2026-12-30, fixed for Kavach 1.2): the player decodes ahead, and calls `finish` at the last packet, which stays right after the fix. The store keeps a picture's GPU texture in a map of its own, not in its entry: on Kavach 1.2.0 a record that holds a texture is copied at each `inout` change (reported 2027-01-01).

**2027-01-02: Linux.** On Linux, `std.video` decodes H.264 through VA-API. Without libva, as in the test container, `video` calls `on_error` with `no decoder: VA-API's library can't be loaded (…); install libva and the GPU's VA-API driver`, and the program goes on. Nobody has played a video through a real VA-API driver yet, in Roop or in Kavach: this laptop's WSL has Mesa's d3d12 video driver, but Ubuntu builds it without decoding. The cases in `tests/media/video/` stay `Only: windows` until such a machine runs them.

Not yet: `Video.reader` for a reader the program opened; sound decoded as it plays, for long videos; the screen kept awake while a video plays; a lost GPU's decoder made again.

