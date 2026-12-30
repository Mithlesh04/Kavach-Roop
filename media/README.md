# roop_media

Sound and video for Roop ([API 7.2 and 7.3](../docs/api/07-media.md#73-sound), [design](../docs/design/media.md#4-sound-and-video)). It is a package of its own, so only a program that plays something gives `Audio`. It uses Roop's public API, its hooks, and `roop.take_seek`, and Kavach's `std.audio`.

| File | Holds |
|---|---|
| [kavach.toml](kavach.toml) | The package, which depends on Roop in the folder above |
| [src/lib.kav](src/lib.kav) | What a program may use |
| [src/player.kav](src/player.kav) | `audio` and `Track`: the player's states, its clock and seeking |

Its cases are in [tests/media/audio](../tests/media/audio/README.md). They are `test` blocks, where Kavach fakes `Audio` with no device, so no case plays a sound on the machine that runs it.
