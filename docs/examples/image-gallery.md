# Image gallery

A photo gallery: one large `img` with `alt` text, a caption, and buttons that move through the photos, wrapping at both ends with `%`. The pictures are made in the program with `std.image`'s `image.new` and given as `roop.Image.pixels`, so no file is read. API [7.1](../api/07-media.md#71-images), [9.3](../api/09-testing.md#93-dumps).

## A gallery shows one photo with its alt text and a caption; Next moves to the second photo.

```kavach
use roop
use roop.{div, p, img, button, text, sheet, use_state, test_app, Do, App}
use std.image

type Photo {
    title: String
    red: UInt8
    green: UInt8
    blue: UInt8
}

const photos = [
    Photo(title: "Beach", red: 240, green: 200, blue: 120),
    Photo(title: "Lake", red: 40, green: 110, blue: 200),
    Photo(title: "Forest", red: 30, green: 120, blue: 60),
]

const gallery_styles = sheet".controls { display: flex; gap: 8px }"

fn picture(photo: Photo) -> roop.Image {
    roop.Image.pixels(image.new(1, 1, [photo.red, photo.green, photo.blue, 255]))
}

fn gallery() -> roop.Node {
    const index = use_state(0)
    const photo = photos[index.get()]
    const count = photos.len()
    div(children: [
        img(id: "photo", src: picture(photo), alt: photo.title, width: 240),
        p(id: "caption", children: [text(`{index.get() + 1} of {count}: {photo.title}`)]),
        div(class: "controls", children: [
            button(id: "prev", on_click: () => index.update(i => (i + count - 1) % count), children: [text("Previous")]),
            button(id: "next", on_click: () => index.update(i => (i + 1) % count), children: [text("Next")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Gallery", height: 400, styles: [gallery_styles], events: [Do.Click(target: "#next")])
    provide App = app {
        while app.wait() {
            app.show(gallery(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
2 of 3: Lake

Previous
Next
```

## A row of thumbnail buttons, one per photo, made in a loop; clicking the third shows it large with its caption.

```kavach
use roop
use roop.{div, p, img, button, text, sheet, use_state, test_app, Do, App}
use std.image

type Photo {
    title: String
    red: UInt8
    green: UInt8
    blue: UInt8
}

const photos = [
    Photo(title: "Beach", red: 240, green: 200, blue: 120),
    Photo(title: "Lake", red: 40, green: 110, blue: 200),
    Photo(title: "Forest", red: 30, green: 120, blue: 60),
]

const gallery_styles = sheet".thumbs { display: flex; gap: 4px }"

fn picture(photo: Photo) -> roop.Image {
    roop.Image.pixels(image.new(1, 1, [photo.red, photo.green, photo.blue, 255]))
}

fn gallery() -> roop.Node {
    const index = use_state(0)
    const photo = photos[index.get()]
    let thumbs: [roop.Node] = []
    for (i, each) in photos.enumerate() {
        thumbs.push(button(id: `thumb-{i}`, on_click: () => index.set(i), children: [text(each.title)]))
    }
    div(children: [
        div(class: "thumbs", children: thumbs),
        img(id: "photo", src: picture(photo), alt: photo.title, width: 240),
        p(id: "caption", children: [text(`{index.get() + 1} of {photos.len()}: {photo.title}`)]),
    ])
}

fn main() {
    const app = test_app(title: "Gallery", height: 400, styles: [gallery_styles], events: [Do.Click(target: "#thumb-2")])
    provide App = app {
        while app.wait() {
            app.show(gallery(key: "root"))
        }
    }
    print(app.text())
}
```

It prints:

```text
Beach
Lake
Forest

3 of 3: Forest
```

## Previous on the first photo wraps to the last, and three Nexts come back to where they started.

```kavach
use roop
use roop.{div, p, img, button, text, sheet, use_state, test_app, Do, App}
use std.image

type Photo {
    title: String
    red: UInt8
    green: UInt8
    blue: UInt8
}

const photos = [
    Photo(title: "Beach", red: 240, green: 200, blue: 120),
    Photo(title: "Lake", red: 40, green: 110, blue: 200),
    Photo(title: "Forest", red: 30, green: 120, blue: 60),
]

const gallery_styles = sheet".controls { display: flex; gap: 8px }"

fn picture(photo: Photo) -> roop.Image {
    roop.Image.pixels(image.new(1, 1, [photo.red, photo.green, photo.blue, 255]))
}

fn gallery() -> roop.Node {
    const index = use_state(0)
    const photo = photos[index.get()]
    const count = photos.len()
    div(children: [
        img(id: "photo", src: picture(photo), alt: photo.title, width: 240),
        p(id: "caption", children: [text(`{index.get() + 1} of {count}: {photo.title}`)]),
        div(class: "controls", children: [
            button(id: "prev", on_click: () => index.update(i => (i + count - 1) % count), children: [text("Previous")]),
            button(id: "next", on_click: () => index.update(i => (i + 1) % count), children: [text("Next")]),
        ]),
    ])
}

fn main() {
    const app = test_app(title: "Gallery", height: 400, styles: [gallery_styles], events: [
        Do.Click(target: "#prev"),
        Do.Click(target: "#next"),
        Do.Click(target: "#next"),
        Do.Click(target: "#next"),
    ])
    provide App = app {
        while app.wait() {
            app.show(gallery(key: "root"))
            if app.renders() == 2 or app.renders() == 5 {
                print(app.text())
            }
        }
    }
}
```

It prints:

```text
3 of 3: Forest

Previous
Next
3 of 3: Forest

Previous
Next
```
