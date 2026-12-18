# What the roop package may do

The `roop` package asks for `Window` and `Clipboard` and nothing else. It never reads or writes files, opens network connections, runs programs, or turns text into code ([API 6.7](../../../docs/api/06-app-and-desktop.md#67-what-the-package-may-do)). What a program's own code uses is checked by Kavach's capabilities ([Kavach spec 8.1](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/08-capabilities-and-agents/01-capabilities.md)).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-test-app-needs-none](basic-test-app-needs-none.kav) | basic | positive | a test app needs no capability |
| [misuse-img-src-is-not-a-path](misuse-img-src-is-not-a-path.kav) | misuse | negative | `src` takes a `roop.Image`, not a path to read |
| [app/open: misuse-pub-fn-without-uses-window](../../app/open/misuse-pub-fn-without-uses-window.kav) | misuse | negative | `roop.open` needs `Window`; linked, not copied |
| [media/video: misuse-file-needs-fs](../../media/video/misuse-file-needs-fs.kav) | misuse | negative | `roop.Video.file` needs `Fs`; linked, not copied |
| [app/dialogs: misuse-pub-fn-without-uses-window](../../app/dialogs/misuse-pub-fn-without-uses-window.kav) | misuse | negative | a dialog from a handler needs `Window`; linked, not copied |
| n/a | settings | | a program's `kavach.toml` granting `roop` less than `Window` and `Clipboard`: the case needs the `roop` dependency's path and where the error is reported, which the corpus format doesn't say yet |
