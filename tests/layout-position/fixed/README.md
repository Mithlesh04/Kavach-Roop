# roop.behaviour.position-fixed

`position: fixed` places a box against the window, whatever its ancestors are, and it doesn't move when a box around it scrolls (CSS Position 3 section 3.6; [API 3.2](../../../docs/api/03-layout-and-text.md#32-what-is-supported): "fixed (to the window)"). Percentages and viewport units are of the window, 400x300 in a test app.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-fixed-to-the-window](basic-fixed-to-the-window.kav) | basic | positive | a toast in the window's bottom right, inside a relative page |
| [script-stays-when-a-box-scrolls](script-stays-when-a-box-scrolls.kav) | script | positive | `Do.Scroll` moves the rows, not the fixed banner |
| [layout.matrix.toml](layout.matrix.toml) | layout | positive, matrix, web | parents × insets × sizes, full |
| n/a | misuse | | bad values are in `styles/position/` |
