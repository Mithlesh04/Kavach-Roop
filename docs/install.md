---
title: Installation
nav_order: 2
nav_exclude: false
---

# Installation

This page takes you from nothing to a desktop app in a window: install Kavach, make a project, add Roop, run it, and build an executable.

## What you need

| System | Roop 0.2.0 |
|---|---|
| Windows 10 or 11, x86-64 | Works: real windows, drawn by the GPU, and the test app |
| Linux, x86-64 | Works: real windows on X11, drawn by the GPU, and the test app. Wayland isn't tried yet. Video needs VA-API ([Linux packages](#linux-packages)) |
| macOS | Not yet: Kavach has no windows on macOS yet |

You need **Kavach 1.3.0 or later**. Roop is a Kavach package: there is nothing else to install, no Node.js and no browser.

**Roop is early.** The API will still change, and text is drawn with a test font, as blocks, until real fonts come.

### Linux packages

A desktop Linux has what Roop needs. A minimal system, such as a server or a container, may lack some of it:

| For | Ubuntu and Debian packages |
|---|---|
| `kavach build` | A C compiler, for linking: `gcc` |
| Windows, on X11 | `libxcursor1 libxrandr2 libxi6 libxkbcommon-x11-0` |
| Drawing with the GPU | A Vulkan driver: `mesa-vulkan-drivers` has one for most GPUs, and one that draws on the CPU where there is none. With no driver at all, Roop draws on the CPU |
| Sound (`roop_media`) | `libasound2t64` (`libasound2` before Ubuntu 24.04 and Debian 13) |
| Video (`roop_media`) | `libva2 libva-drm2` and the GPU's VA-API driver: `intel-media-va-driver` for Intel, `mesa-va-drivers` for AMD. Without them `video` calls its `on_error` with the reason |

## 1. Install Kavach

Follow [Kavach's install steps](https://github.com/Mithlesh04/kavach#install). On Windows, one script installs the newest release.

Then check it:

```text
kavach --version
```

It prints `kavach 1.3.0` or later.

For VS Code, install [Kavach's extension](https://github.com/Mithlesh04/kavach/blob/main/editors/vscode/README.md#install). It shows errors as you type, and has hover, go to definition and completion.

## 2. Make a project

```text
kavach new hello
cd hello
```

`kavach new` writes a `kavach.toml`, a `src/main.kav` and a `.gitignore`.

## 3. Add Roop

Add these lines to the end of `kavach.toml`:

```toml
[dependencies]
roop = { git = "https://github.com/Mithlesh04/Kavach-Roop", tag = "v0.2.0", can = ["Window", "Input", "Clock", "Clipboard"] }
```

- `tag` picks the Roop release. The [releases page](https://github.com/Mithlesh04/Kavach-Roop/releases) lists them.
- `can` lists what Roop may do on your machine: open windows, read their keys and mouse, wait for timers, and use the clipboard. Nothing else: no files, no network, no sound. Kavach checks it when compiling.

Write the line yourself. `kavach add` also works, but it grants Roop more than these four.

For sound and video, add Roop's media package too ([API 7.2](api/07-media.md#72-video)):

```toml
roop_media = { git = "https://github.com/Mithlesh04/Kavach-Roop", dir = "media", tag = "v0.2.0", can = ["Audio", "Window", "Input", "Clock", "Clipboard"] }
```

Kavach fetches Roop the first time you run or build. `kavach update` fetches it again.

## 4. Write the app

Put this in `src/main.kav`, in place of what is there:

```kavach
use roop
use roop.{div, h1, p, button, use_state, sheet, App}

const look = sheet".card { display: flex; flex-direction: column; gap: 12px; padding: 24px }"

fn counter() -> roop.Node {
    const count = use_state(0)
    <div class="card">
        <h1>Hello, Roop</h1>
        <p>You clicked {count.get()} times.</p>
        <button on_click={() => count.update(n => n + 1)}>Click me</button>
    </div>
}

fn main() ! Error uses Window, Input, Clock {
    const app = try roop.open(title: "Hello", width: 400, height: 300, styles: [look])
    provide App = app {
        while app.wait() {
            app.show(counter(key: "root"))
        }
    }
}
```

- `counter` is a component: a function that gives a `roop.Node`. `<div>…</div>` is a call of the function `div` ([API 1.6](api/01-elements.md#16-the-html-shaped-form)).
- `use_state` keeps a value between renders, as in React. Clicking the button changes it, and the window draws again.
- `sheet"…"` is a style sheet, written as CSS.
- `roop.open` opens the window. `provide App = app { … }` gives the hooks their app, and the loop shows the app each time something changed. It ends when the window closes.
- `uses Window, Input, Clock` says what `main` may do. It must fit the `can` of step 3.

## 5. Run it

```text
kavach run
```

A window titled "Hello" opens. Click the button, and the count goes up. Close the window to stop.

## 6. Build an executable

```text
kavach build
```

It writes `.kavach/bin/hello.exe` (`hello` on Linux): one file, with no runtime to install next to it. A built program is much faster than `kavach run`, which interprets. `kavach build --release` makes the build to ship.

## 7. Test it without a window

`roop.test_app` runs the same components with no window. It plays clicks and keys you list, and prints what a person would see, so tests run anywhere, servers included. [Your first app](learn/first-app.md) starts with it, and [Events and tests](learn/events-and-tests.md) goes further.

## The project's files

```text
hello/
├── kavach.toml        the package, and Roop's line
├── kavach.lock        the exact Roop commit, written by Kavach
├── src/
│   └── main.kav       your app
├── kavach_modules/    Roop's code, fetched (not committed)
└── .kavach/           builds and caches (not committed)
```

Split the app into more files under `src/` as it grows: each file is a module, used with `use`.

## Update Roop

Change `tag` in `kavach.toml` to the new release, then:

```text
kavach update
```

## When something goes wrong

| You see | Why, and what to do |
|---|---|
| `use_state was called with no app around it` | A hook ran outside `provide App = app { … }`. Put the loop inside it, as in step 4. |
| `UiError.NoDisplay` | There is no screen, as on a server. Use `roop.test_app` there. |
| ``… in the package `roop` uses Window, which the package isn't granted`` | Roop's `can` in `kavach.toml` lacks one of the four of step 3. Add it. |
| `no decoder: VA-API's library can't be loaded` (Linux) | A video needs libva and the GPU's VA-API driver ([Linux packages](#linux-packages)). |
| The text is blocks | Real fonts aren't built yet: text uses a test font. |

## Next steps

- [Learn](learn/README.md): four short pages, from a first app to a tested one.
- [Examples](examples/README.md): a counter, forms, lists, tabs, a shopping cart.
- [API](api/README.md): every element, style, hook and event.
