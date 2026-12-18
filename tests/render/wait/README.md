# roop.App.wait

`app.wait() -> Bool` gives `true` once at the start, then each time a new render is needed, and `false` when the window has closed. In a test app it plays the script: it runs the last render's effects and finishes its tasks, applies the queued writes, and takes the next event only when no render is needed; with no event left and nothing pending it gives `false`. API [4.1](../../../docs/api/04-state-and-hooks.md#41-the-render-loop), [9.1](../../../docs/api/09-testing.md#91-the-test-app).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-first-call-renders](basic-first-call-renders.kav) | basic | positive | no events: one render |
| n/a | forms | | one form: a method of `App` with no arguments |
| n/a | inputs, types, nest, chain | | it takes nothing and gives a `Bool` the loop reads |
| [places-provide-around-the-loop](places-provide-around-the-loop.kav) | places | positive | the loop inside a `provide` block |
| [edges-events-that-change-nothing](edges-events-that-change-nothing.kav) | edges | positive | a `Wait`, a resize and a scale that change nothing: still one render |
| n/a | misuse | | the root call's mistakes are in [root-call](../root-call/README.md) |
| [fails-no-element-matches](fails-no-element-matches.kav) | fails | failure | a scripted target nothing matches |
| [script-three-clicks](script-three-clicks.kav) | script | positive | three clicks, four renders, then `false` |
| n/a | recipes | | every recipe in the corpus is a render loop |
| n/a | stages | | the loop runs only while the program runs |

Render counts for N events are in [renders](../renders/README.md); what makes a render happen is in [render-causes](../render-causes/README.md).
