# roop_media.audio

`audio(id, source, playing, …)` plays a sound and shows nothing ([API 7.3](../../../docs/api/07-media.md#73-sound)). Each case is a `test` block: Kavach fakes `Audio` there with no device, so the player goes on by the window's clock, which only `Do.Wait` moves, and no case makes a sound. [assets/tone-1s.wav](assets/tone-1s.wav), one second of a tone, is made by `scripts/make-test-assets.py`.

| Case | Category | About |
|---|---|---|
| [basic-plays-to-the-end](basic-plays-to-the-end.kav) | basic | played to its end, `on_end` once |
| [attrs-paused-never-ends](attrs-paused-never-ends.kav) | attrs | `playing: false` waits |
| [attrs-looped-ends-each-time](attrs-looped-ends-each-time.kav) | attrs | `looped` calls `on_end` at each end |
| [attrs-on-time-four-times-a-second](attrs-on-time-four-times-a-second.kav) | attrs | `on_time` four times a second |
| [script-seek-from-a-handler](script-seek-from-a-handler.kav) | script | `roop.seek` from a handler, and `start` |
| [fails-bytes-not-sound](fails-bytes-not-sound.kav) | fails | bytes that aren't a sound: `on_error` once |
| [edges-leaving-stops-it](edges-leaving-stops-it.kav) | edges | a player taken away never ends |
