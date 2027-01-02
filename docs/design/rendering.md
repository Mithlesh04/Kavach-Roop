# Rendering and execution

**Status: approved by a maintainer (2026-12-19), with every answer proposed at its end. Partly built: see [Built so far](#built-so-far).** It says how Roop goes from a person's click to pixels, what may happen when, and how the parts stay separate so that one can change without breaking the rest. Pictures, canvas, SVG, video and other elements are in [media.md](media.md).

No design can promise zero bugs. This one does three things instead: it makes whole kinds of bug impossible by its structure, it names every loophole found so far with the rule that closes it, and it gives each rule a test.

## 1. The parts

Each part turns one value into the next. A part sees only the value it is given, never how it was made.

```
program → nodes → styled tree → boxes → scene → pixels
            1          2           3       4       5
```

| # | Part | Takes | Gives | Never does |
|---|---|---|---|---|
| 1 | Elements, components | Props and state | `Node` | Know about style, size or time |
| 2 | Style | `Node`, sheets, what is hovered or focused, the clock | Each element's computed style | Measure anything |
| 3 | Layout | Styled tree, window size, fonts, natural sizes | Boxes and lines, in CSS pixels | Know about colours or screens |
| 4 | Scene | Boxes and styles | A list of drawing commands | Read the tree again later |
| 5 | Surface | Scene | Pixels, by GPU or CPU | Decide what is drawn, or where |

Beside them stand the **scheduler** (when each part runs), the **hook store** (state between renders), the **media store** (decoded pictures, players) and the **platform** (window, input, screen readers).

**Rules that keep them apart:**

- A part uses only the types of the parts before it. A script checks the `use` lines, so a wrong one fails the repository's check.
- Every value between parts is plain data: it can be printed, compared and tested alone. No part keeps a hidden link into another.
- Parts 2 to 4 are pure functions. The same input gives the same output, so they can be run again, skipped or moved to another core.

## 2. What runs when

### One turn of the loop

1. Take the next event. The picture on the screen says which element it is for; the **latest render** says what its handler is and whether it is disabled ([events.md](events.md)).
2. Run its handlers. State writes are queued.
3. Apply the writes together.
4. If a state changed, call the program's components: `app.wait()` gives `true`, and the program calls `app.show(...)`.
5. If a state changed, or hover, focus, scrolling, the window's size, its scale, a setting or the clock did, run style, layout and scene again, from the first part that the change touches.
6. Give the new places to the click areas and the screen reader's tree.
7. Run effects, children first. Their writes go back to step 3.
8. When no event waits and the window must be drawn, draw it.

### Rules

- **Each click, key or typed text gets its own turn before the next one is handled.** Otherwise two quick clicks on `count.set(count.get() + 1)` would add 1. Drawing is different: many renders may share one picture.
- **Moves and resizes are joined;** scroll distances are added up.
- **One picture is one state.** A picture is never made from half of a change.
- **A window has a mark "must be drawn".** It is set by a new scene, the system's `Redraw`, a new size, coming back from minimised, a new surface, and a picture that failed. Only a picture that surely reached the screen clears it. At most one is drawn per screen refresh. So an idle window costs nothing, and an uncovered one is never blank.
- **Components call the program only for state.** Hover, focus, scrolling, size and animation restyle without it. This changes API 4.1 and 9.1, which call it for all of these. In a test app `wait` still gives `true` each time, so a script can look.
- **Handlers, effects and components run on one task, one at a time.** Slow work belongs in `use_task`.

### Work in the background

Kavach ends a task when the function that started it returns (spec 9.2). A task started inside `app.wait()` would therefore be lost at the next render. I tested this: such a task never finished. The test app hides it, because it finishes tasks at once.

So one worker lives as long as the app and runs every `use_task`, decoder and player. Since Kavach 1.1.0 the app owns it in a `Tasks` (Kavach 9.2): `roop.open` starts it, and it is cancelled when the app drops, so `main` has no line for it:

```kavach
fn main() ! Error uses Window, Input, Clock {
    const app = try roop.open(title: "Shop")
    provide App = app {
        while app.wait() { app.show(<shop key="root" />) }
    }
}
```

- The test that failed inside `wait` passed with such a worker.
- A program that needs the worker and has none stops with a panic that shows this line.
- A result is queued as a write and wakes the window. A state may be written from a task in the same way, and the next turn applies it.
- Better would be a value that owns tasks, so that `roop.open` could hold them and the line could go. That is asked of Kavach.

### Pictures in motion

**`use_frame(run: fn(Int))`**, a new hook, is for canvases and games. A frame is an event of its own: it is taken in step 1, at most once per screen refresh, while a component with `use_frame` is in the tree and its window is shown. It comes also when the last one changed nothing. In a test app, `Do.Wait` gives one every 16 ms.

### When things go wrong

| What | Result |
|---|---|
| A panic in a handler, effect, interval, task or `draw` | Caught, reported with its place, its queued writes dropped. A canvas keeps its last picture |
| A panic in a component | Ends the program, as 4.1 says |
| A panic in Roop's own drawing | The last picture stays, and the fault is reported once |
| An effect that writes state every time | After 100 rounds with no event between, a panic that names the hook's place. **Today Roop never ends** (tested) |
| A state write while rendering or drawing | Refused, as 4.3 says |
| A handler that never returns | The window can't answer. The design can't prevent it; after 1 second a development build names the handler |

## 3. The scene

A scene is a list of few, simple commands. Everything Roop draws is made of them: CSS boxes, text, SVG and canvases.

| Command | Draws |
|---|---|
| `Box` | A rectangle with round corners: filled, with borders, or a shadow |
| `Glyphs` | Shaped text |
| `Shape` | Any path, filled, from a coverage mask |
| `Picture` | An image, video picture or canvas |
| `Layer` | A scene drawn apart, then put down with an opacity |

Each command has a fill (colour or gradient), a transform, a clip and a place in the window. A new CSS feature must be written with these. A sixth command needs a maintainer's yes, because both surfaces then have to draw it.

**Order** is that of CSS 2.2, Appendix E: stacking contexts, then negative `z-index`, blocks, inlines, placed boxes, positive `z-index`.

**Clicks use the same order, read backwards.** Layout gives a list of click areas in that order, apart from the scene, because a box that paints nothing can still be clicked. It and the screen reader's tree are replaced after every layout, even when the picture stays the same. Today Roop works out drawing and clicking separately, and one `z-index` case fails for that reason.

**Clipping.** One rectangle and one round rectangle per command are worked out in the shader, with smooth edges. A second round clip inside the first, or a clip under a rotation, becomes a `Layer`. Kavach's mask holds one mark per pixel, so it can do neither nesting nor smooth edges.

**Numbers.** Every number is made finite and held within ±16,777,216 when a command is made. Finite isn't enough, as Kavach panics for some sizes. So a clip is cut to its window first and never negative; text under 1 pixel isn't drawn, and text over 1,000 is scaled up from 1,000; a mask over 4,096 pixels is made of tiles.

**Whole pixels.** Box edges are rounded to the screen's pixels, so neighbours leave no gap at a scale of 1.25. A border that shows is at least one pixel. Layout isn't changed by this.

## 4. Pixels

**There are two surfaces and one set of drawing rules.** A Kavach `gpu fn` is also an ordinary function on the CPU (spec 15.1; tested). The shapes, borders, shadows and gradients are such functions, given the pixel's place and size, so both surfaces work them out with the same code. Reading a picture and putting one colour over another differ: the GPU's hardware does them, and the CPU surface does them itself. Those two are where the surfaces could drift apart, so test 2 of section 8 watches them.

| Surface | Used when |
|---|---|
| GPU | There is one, real or the system's software one |
| CPU | There is none when the window opens; and in tests, for `app.pixels()` |

A window keeps the surface it opened with, since Kavach allows no change. On Linux with X11 and no GPU at all, Kavach 1.1.0 shows the CPU's pixels too.
**Colours mix as real light.** Browsers mix colours by their stored numbers, as the CSS standard says. Those numbers aren't amounts of light, so the result is darker than it should be: fades look muddy, and smooth edges too heavy. Roop mixes light itself. Kavach's GPU already works so. The GPU surface draws into a picture of 16-bit floats, 8 bytes a pixel, then turns it into the window's 4 once: a picture of bytes would round each draw's opacity to 1 / 255, which shows at the edges of dark shapes. That is 24 MB for a 1920 × 1080 window, with the window's own.

| On white | Browser | Roop |
|---|---|---|
| 50% black | 128 | 188 (measured) |
| A shadow of 10% black | 230 | 243 |

- **Solid colours are the same** as in a browser. Only what is half-transparent, blurred or at an edge differs.
- **What a developer will notice:** a shadow or a tint copied from a web page or from Figma looks lighter, because its number was chosen by eye for the other way of mixing. It needs a higher opacity. The documentation says so, and the shadows of the `tw` classes are chosen again by eye.
- **Gradients** go through OKLab, so each step looks equally large and the middle of red to green isn't brown.
- **Text** needs care: mixed as light, dark letters look thinner and light ones bolder. One small curve evens this out, as other text engines have. It is chosen by looking, on both light and dark.
- `app.style(...)` gives the same values as before. Only pixels change.

**Only the changed part is drawn again.** Each surface keeps its last picture and scene. The commands before the first difference and after the last one are the same in both scenes, in the same order, so a pixel outside every command between them, old and new, can't change. The box around those commands is drawn again, clipped to it, and the rest of the picture is kept. A new size or scale draws it whole.

**Paths** (SVG, canvas, dashed curves) are turned into coverage masks on the CPU, kept by shape and scale, and drawn as pictures. Both surfaces then have the same smooth edges. A path that changes every frame costs more; that must be measured.

**Text** uses glyph pictures for each font and size, in pages of at most 4,096 pixels, as a bigger one is a panic in Kavach. Letters stand on whole pixels.

**A lost GPU** (driver update, sleep, unplugged) loses only copies. The scene and every picture's source stay in memory, so the surface is made again, on the next GPU if the first is gone, and the same scene drawn. A video makes a new decoder and reads again from the last full picture before its place. The program isn't told, and no state changes.

## 5. Memory

| Kept | Until |
|---|---|
| Hook state | Its component leaves the tree |
| A decoded picture | The store is over its limit (256 MB) and it is neither in view nor one window's height away: oldest first. It is decoded again when it comes near |
| Glyph pages, path masks | Not used for 60 pictures |
| A player (video, sound) | Its element leaves the tree |

A store never holds an element, and an element never holds the store, so no cycle can keep memory alive. A test opens and closes every element 10,000 times and checks that memory stays level.

## 6. Easy to change

**Adding an element touches three places:** its row in the catalog, one file, its cases. The file fills in one interface:

```kavach
interface Content {
    fn size(self, at: Moment) -> Natural                  // width, height, ratio: each may be missing
    fn paint(self, at: Moment, area: Area, inout scene: Scene)
    fn next_change(self, at: Moment) -> Int?              // when it needs another picture
    fn hit(self, at: Moment, x: Float, y: Float) -> Int?  // which part, as a path of an SVG
    fn arrive(self, at: Moment)
    fn leave(self, at: Moment)                            // stops what it started
}
```

A `Moment` is everything an element may ask, to read only: the clock, the scale, its computed style, the settings, and a view of the media store. A new need is a new field there, so the elements that exist don't change.

Style, layout, the scheduler and the surfaces know only `Content`. None of them has a list of element names, so none changes when an element is added.

| Change | Touches | Doesn't touch |
|---|---|---|
| A new CSS property that only paints | Catalog, scene | Layout, surfaces, elements |
| A new way to lay out | One layout file | Style, scene, surfaces |
| A new video format or system | A reader package that fills in `PacketReader` | Roop |
| A faster surface | That surface | Everything else |
| A new attribute | Catalog, its element | Programs: it has a default |

**What programs may build on** is small and listed in `lib.kav`: elements, hooks, components, `css` and `sheet`, `canvas`, `Image.pixels`. The parts inside are not offered, so they can change at any time.

**Growing without breaking:**

- A new attribute always has a default. A public union gets a new variant only with a note in the release.
- Facts stay in the catalog and code is generated from it, so a list is never written twice.
- Sound and video are a package of their own, `roop-media`, from the start. They need `Audio`, and Kavach refuses to build a program whose package asks for a capability it wasn't given. Inside Roop, they would break every program that plays nothing.
- Each part has its own tests on plain data, so a failure names the part.

**Growing in size.** Style and layout of an unchanged subtree are kept. Long lists show only the rows in view (a `virtual_list` component). These come after measuring, and their results must equal the slow way's, which stays as the check.

## 7. Loopholes and what closes them

| Loophole | Closed by | Test |
|---|---|---|
| Two quick clicks lose a write, or press a button twice that the first one disabled | A turn for each, with the latest render's handlers | Two clicks in one batch add 2; Save that disables itself saves once |
| A click lands on what moved meanwhile | The target is found in the picture on the screen | Content shifts between press and release |
| Press on one element, release on another | A click goes to the nearest parent of both, as in the DOM | Every pair in a small tree |
| Endless effects | 100 rounds, then a panic | The program tested above |
| Background work dies at the next render | One worker, started in `main` | Hover while loading, with a real clock |
| A task ends after its component left | Its result is dropped | Leave while loading |
| An element leaves during its own handler | The handler finishes; its writes to dropped state do nothing | A button that removes itself |
| Focus on an element that left or was disabled | Focus goes nowhere, and `on_focus(false)` isn't called on what is gone | Each way to leave |
| State written from `draw` | Refused | Exists |
| An uncovered window stays blank, as its scene didn't change | The mark "must be drawn" | Cover and uncover; lose the GPU between two pictures |
| A clear box over a button lets the click through | Click areas apart from the scene | A box with a handler and no colour |
| An image so big it fills memory | Limits before decoding, from its header | A header claiming 60,000 × 60,000 |
| Minimised window keeps drawing | No scene for a window of size 0; timers go on | Pictures counted while minimised |
| Waiting for the screen blocks clicks on a hidden window | Drawing waits in its own step, after events; to be checked on Wayland | Hide the window, then click in another |
| Scale changes between layout and drawing | The scene carries the scale it was made for; a new one is made first | Change it at every step |
| Two windows share a picture, one closes | The store counts users | Open and close in any order |

## 8. How we will know

1. **Rules as properties.** Random trees, styles and event scripts run through Roop, checking what must always hold: no panic, finite numbers, children after parents, the same result twice, memory level at the end.
2. **Two surfaces, one picture.** Every scene is drawn by both; no part of a colour may differ by more than 2 of 255.
3. **Against browsers.** Layout, computed style and the pixels of solid colours are compared with Chromium and Firefox. Where Roop mixes colours better than they do, the right value comes from a small, separate calculator in another language, so one mistake can't be in both.
4. **Against itself.** Each shortcut (kept subtrees, skipped pictures) is compared with the plain way.
5. **Broken input.** Damaged pictures, SVG and video, made by changing bytes of good files.
6. **Two engines.** Everything runs interpreted and as native code.
7. **Every bug found gets a case** before it is fixed.

**First goals, to be measured, not promised:** 1,000 elements re-rendered in under 4 ms in native code; 10,000 in under 30 ms; no processor time while idle.

## 9. Order of work

1. The fixes that need no new design: the worker for background work, endless effects, one paint order for clicks and drawing.
   Then the events of [events.md](events.md), as they change the API most.
2. The scene, and the CPU surface with `app.pixels()`. The visual cases can then run.
3. `roop.open` with the GPU surface.
4. Pictures, then canvas and SVG, then sound, then video.
5. Measuring, then the kept subtrees.

## Settled by a maintainer (2026-12-19)

| # | Question | Answer |
|---|---|---|
| 1 | What calls the program's components | Only state. Hover, scrolling, size and animation restyle without them. API 4.1 changes |
| 2 | The line `spawn app.work()` in `main` | Yes, until a Kavach value can own tasks. Gone since Kavach 1.1.0 (2026-12-30) |
| 3 | `use_frame` as a new hook | Yes |
| 4 | Rounds of effects before a panic | 100 |

**Settled by a maintainer (2026-12-19):** colours mix as real light, and browser faults are not copied.

**Asked of Kavach, and given in 1.1.0:** a value that owns tasks (`Tasks`), so the worker's line went; how to tell that a window is hidden (`Event.Covered`); pixels without a GPU on X11.

## Built so far

**2026-12-22: the scene and the CPU surface** (step 2 of section 9), with `app.pixels()`.

- `src/scene.kav` makes the scene from boxes and styles: backgrounds, gradients, borders (solid, dashed, dotted), shadows, the test font's letters, opacity and transforms as layers, and the clips of `overflow`. `src/paint.kav` gives each stacking context's steps, so drawing and clicking keep one order.
- `src/surface.kav` draws it on the CPU, mixing as light; `src/cover.kav` holds the shapes' coverage, to be shared with the GPU surface.
- Cases: `tests/pixels/`, with values worked out apart, in Python.

Not yet: the commands `Shape` and `Picture` (images, canvas, SVG), the curve that evens out text, outlines, `background-repeat` and `background-size`, borders `double`, `groove`, `ridge`, `inset` and `outset` (drawn solid for now), an inline box split over lines (each part gets all four borders), boxes placed outside a clipping parent (they are clipped by it), whole-pixel edges at scales such as 1.25, and the second round clip as a `Layer`.

**2026-12-22: `roop.open`** (step 3, first part): a real window. `src/live.kav` takes the window's events (mouse, wheel, keys, typed text, size, scale, the desktop's settings, closing) through the same code as a test app's script, and draws each new scene with the CPU surface, shown with Kavach's `win.present`. Tested with Kavach's fake window.

**2026-12-22: the worker** of section 2 runs each `use_task` and wakes the window when a timer or an animation is due; the window's clock is the real one. Since 2026-12-30 `roop.open` starts it in the app's `Tasks`. Tried in a real window, interpreted and built. Drawing a 480 × 300 window on the CPU takes about 1.5 s interpreted (10 s before a table for sRGB and a quick way for plain boxes), so `kavach run` is slow to answer; a built program is fast.

**2026-12-30: Kavach 1.1.0.** Files dropped on a real window go to the element under them, all files of one drop together. A covered window (`Event.Covered`) isn't drawn until it shows again. `use_task` works in a built program.

**2026-12-30: the GPU surface** (step 3). `src/gpu_shapes.kav` holds the shapes, gradients and clips as `gpu fn`s, rule for rule as `cover.kav` and `light.kav`; `src/gpu_surface.kav` turns a scene into lists every pixel reads and draws each box as one rectangle, a faded layer into a canvas first. `roop.open` draws with it, and with the CPU where there is no GPU at all. `app.gpu_pixels()` gives its picture, and `tests/pixels/surfaces/` holds test 2 of section 8: no part more than 2 of 255 from the CPU's. In a real window under `kavach run`, a window of a gradient, a shadow and round corners now takes about 40 pictures a second, held back by the timer, against under one on the CPU.

**2026-12-30: only the changed part** is drawn again (section 4), by `src/damage.kav`. Both surfaces keep their last picture: the CPU its pixels, the GPU its canvas of floats. `tests/pixels/surfaces/values-changed-part.kav` is test 4 of section 8: pictures drawn from the last one equal pictures drawn whole, on both surfaces, and it fails when the part is worked out wrong. Under `kavach run`, a click that picks one row of 100 in an 800 × 600 window took 0.9 s on the CPU instead of 7.3 s, and a scene that didn't change draws nothing again: the kept picture is shown.

**2027-01-02: Linux.** Tried on Ubuntu 24.04 with Kavach 1.3.0, on X11 (Xvfb) with Mesa's software Vulkan driver (lavapipe): every case the runner runs passes but the known timeout (741 of 744, the same as Windows once two cases allowed the GPU's rounding, below); a real window under `kavach run` and built opens (2.5 s and 0.5 s), draws as on Windows, takes real clicks (xdotool), and ends its loop when asked to close (`WM_DELETE_WINDOW`); `tests/app/open/` passes, `NoDisplay` included. Two cases expected the GPU's exact colours: lavapipe rounds half-covered black over white to 187, Windows' GPU to 188, both inside API 9.3's 2 of 255, so they now check that instead.

Not yet: the two surfaces still have two copies of the shapes (the CPU's could call the `gpu fn`s, which run on the CPU too); a lost GPU (section 4) isn't opened again yet, so the window stops drawing; Wayland untried; typed text from input methods; menus, text dropped, the tray and screen readers in a real window; the pointer's shape.
