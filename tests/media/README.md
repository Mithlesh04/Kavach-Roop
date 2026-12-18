# media

Images, video, canvas and fonts ([API 7](../../docs/api/07-media.md)). Sound isn't an element: it is Kavach's `std.audio`, called from a handler, and has no cases here.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [img](img/README.md) | `roop.img` | 10 files, 20 cases | sizes, `object-fit`, `alt`, decode failures, pictures made with `std.image`, animated GIF frames |
| [video](video/README.md) | `roop.video` | 4 | playing to the end and paused (platform), an unplayable file, `Fs` for `Video.file` |
| [canvas](canvas/README.md) | `roop.canvas` | 4 | `draw` after each render, its role and name, a state write in `draw`, the `Painter` parameter |
| [fonts](fonts/README.md) | `roop.Font` | 2 | `font-family` fallback, `@font-face` refused |

## Not covered yet

- The `Painter`'s methods: API 7.5 names what it draws but gives no signatures.
- `on_time`, `at` and `looped` on a video: the API gives no exact times.
