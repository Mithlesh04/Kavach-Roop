# roop_media

Sound and video for Roop ([API 7.2 and 7.3](../docs/api/07-media.md#73-sound), [design](../docs/design/media.md#4-sound-and-video)). It is a package of its own, so only a program that plays something gives `Audio`. It uses Roop's public API, its hooks, `roop.take_seek`, `roop.video_frame`, `roop.Image.texture` and `roop.give_texture`, and Kavach's `std.audio` and `std.video`.

| File | Holds |
|---|---|
| [kavach.toml](kavach.toml) | The package, which depends on Roop in the folder above |
| [src/lib.kav](src/lib.kav) | What a program may use |
| [src/player.kav](src/player.kav) | The player `audio` and `video` share: its states, its clock and seeking |
| [src/audio.kav](src/audio.kav) | `audio` and `Track` |
| [src/video.kav](src/video.kav) | `video` and `Video`: an MP4 file's pictures decoded a little ahead of the clock, and its sound |
| [src/packets.kav](src/packets.kav) | `PacketReader`: a file's streams and their packets, for a reader of any kind of file |
| [src/mp4.kav](src/mp4.kav) | The MP4 reader, which trusts no size in the file |

Its cases are in [tests/media/audio](../tests/media/audio/README.md) and [tests/media/video](../tests/media/video/README.md). The sound cases are `test` blocks, where Kavach fakes `Audio` with no device, and the video cases are muted, so no case plays a sound on the machine that runs it.
