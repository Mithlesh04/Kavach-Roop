# roop.video

`video(source, playing = false, muted = false, looped = false, at = none, on_time = none, on_end = none)` is a controlled element: it plays while `playing` is `true`. `roop.Video.file(path)` needs `Fs`; `roop.Video.bytes(b)` doesn't. Decoding goes through each system's media framework, and a file it can't play shows a black box and calls nothing ([API 7.2](../../../docs/api/07-media.md#72-video)).

A clip that really plays needs the system's decoder, so those cases are `Tier: platform` and embed a clip, `media/two-seconds.mp4`, that the platform run provides.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-plays-to-the-end](basic-plays-to-the-end.kav) | basic | positive, platform | `on_end` once the clip has played |
| [attrs-paused-never-ends](attrs-paused-never-ends.kav) | attrs | positive, platform | `playing: false` never plays |
| [fails-unplayable-calls-nothing](fails-unplayable-calls-nothing.kav) | fails | positive | bytes that aren't a video call nothing |
| [misuse-file-needs-fs](misuse-file-needs-fs.kav) | misuse | negative | `roop.Video.file` in a `pub` function needs `uses Fs` |
| n/a | attrs | | `on_time` is called "about four times a second", so its count isn't exact; `at` and `looped` need a decoder's exact times |
| n/a | layout | | the API doesn't give a video's size before or without a picture |
