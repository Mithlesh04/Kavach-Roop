---
title: Home
nav_order: 1
nav_exclude: false
---

# Roop

Desktop apps for [Kavach](https://kavachlang.com/), written the way the web is written: HTML-shaped elements, CSS, React-style hooks. They compile to native code, with no browser and no JavaScript.

```kavach
fn counter() -> roop.Node {
    const count = use_state(0)
    div(children: [
        p(children: [text(`Count: {count.get()}`)]),
        button(on_click: () => count.update(n => n + 1), children: [text("+1")]),
    ])
}
```

- **Web names, web meaning.** `div`, `button`, `flex`, `grid`, `:hover`, `var(--accent)` behave as the HTML and CSS standards say. What Roop can't match, it refuses when compiling.
- **Checked while compiling.** A misspelt CSS property or a wrong value is a compile error.
- **Better than browsers where they are wrong.** Half-transparent colours mix as real light, so fades and shadows aren't muddy. More such fixes are designed: a disabled button that still shows its tooltip, Enter held down that submits once ([the list](design/events.md#6-where-roop-is-better-than-browsers-on-purpose)).
- **Tested the way it runs.** A test app plays clicks and keys with no window, and prints the text, the layout, the screen reader's view or the pixels.

**Status: early.** Elements, styles, layout, events, hooks, drawing and the test app work, and `roop.open` opens a real window, drawn on the CPU for now. Timers, animations and background tasks run only in the test app so far.

| Start here | |
|---|---|
| [Learn](learn/README.md) | Four short pages, from an empty folder to a tested app |
| [Examples](examples/README.md) | Small apps: a counter, forms, lists, tabs, a wizard, a shopping cart |
| [API](api/README.md) | Every element, style, hook, event and test call |
