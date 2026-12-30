# roop_media.video

`video(id, source, playing = false, muted = false, looped = false, start = 0.0, on_end, on_error, on_time, ...)` plays an MP4 file's pictures, with the player `audio` has ([API 7.2](../../../docs/api/07-media.md#72-video)). Decoding needs Kavach's `std.video`, on Windows today, so those cases say `Only: windows`. Each is muted, so none opens a sound output.

The clip, `assets/two-seconds.mp4`, is written by [scripts/make-test-video.py](../../../scripts/make-test-video.py), byte for byte the same on every machine: 64 × 64 at 5 pictures a second, the first second red and the second blue, every macroblock raw (I_PCM), with an AAC track of silence.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-plays-to-the-end](basic-plays-to-the-end.kav) | basic | positive, Windows | `on_end` once the clip has played |
| [attrs-paused-never-ends](attrs-paused-never-ends.kav) | attrs | positive, Windows | `playing: false` never plays |
| [values-picture-of-its-time](values-picture-of-its-time.kav) | values | positive, Windows | the picture of `start`, of the clock, and of a seek, on the GPU; a black box on the CPU |
| [fails-unplayable-calls-nothing](fails-unplayable-calls-nothing.kav) | fails | positive | bytes that aren't a video call `on_error` only |
| [fails-box-past-its-parent](fails-box-past-its-parent.kav) | fails | positive | a box that runs past the end of the file fails the player |
