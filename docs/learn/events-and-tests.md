---
nav_order: 4
---

# 4. Events and tests

A click reaches the element clicked first, then each element around it, as on the web. A handler that takes the event can stop it there.

<!-- program: events-and-tests.kav -->
```kavach
use roop
use roop.{button, css, div, test_app, Click, Do}
use std.image

fn pixel(img: image.Image, x: Int, y: Int) -> String {
    const k = (y * img.width + x) * 4
    `{img.pixels[k]} {img.pixels[k + 1]} {img.pixels[k + 2]}`
}

fn main() {
    // A test app plays these events, as a person would, with no window.
    const app = test_app(width: 200, height: 100, events: [Do.Click(target: "#save"), Do.Click(target: "#delete")])
    while app.wait() {
        app.show(
            <div on_click={() => print("the card heard a click")}>
                <button id="save" on_click={() => print("saved")}>Save</button>
                <button id="delete" on_click={(e: Click) => {
                    print("deleted")
                    e.stop()             // the card above doesn't hear this one
                }}>Delete</button>
                <div id="shade" style={css"width: 40px; height: 20px; background-color: #000000; opacity: 0.5"} />
            </div>
        )
    }
    // Half-transparent black on white mixes as light: 188, where a browser gives 128.
    const shade = app.box("#shade")
    print(pixel(app.pixels(), Int(shade.x) + 5, Int(shade.y) + 5))
}
```

It prints:

```text
saved
the card heard a click
deleted
188 188 188
```
<!-- end program -->

- **The click on Save travels up:** Save's handler runs, then the card's.
- **Delete stops its click** with `e.stop()`, so the card doesn't hear it.
- **A handler may take no argument,** as `() => …`, or the event, as `(e: Click) => …`.
- **`test_app(events: […])`** plays clicks, keys, typing and waiting, in order. `app.text()`, `app.a11y()`, `app.layout()` and `app.style()` print what a person or a screen reader would get.
- **`app.pixels()`** draws the window and gives its pixels. Here half-transparent black on white is 188, half the light, where a browser gives 128.

The API: [5.1 Handlers](../api/05-events-and-input.md#51-handlers), [5.2 The order events go in](../api/05-events-and-input.md#52-the-order-events-go-in), [9. Testing](../api/09-testing.md).
