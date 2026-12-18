# roop.behaviour.render-causes

A new render is needed when a state's value changed, the window's size or scale changed, the system's settings changed, a `use_task` finished, an animation or transition is running, or a style sheet changed. A write that leaves the value `==` to what it was needs none. In a test app, `wait` gives `true` only when a render is needed, so `app.renders()` counts the causes. API [4.1](../../../docs/api/04-state-and-hooks.md#41-the-render-loop), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [9.1](../../../docs/api/09-testing.md#91-the-test-app).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-a-state-change](basic-a-state-change.kav) | basic | positive | a click that changes a state: 2 renders |
| [edges-an-equal-value](edges-an-equal-value.kav) | edges | positive | an effect writes the value the state has: 1 render |
| [mix-a-task-ends](mix-a-task-ends.kav) | mix | positive | a task's end renders with no event |
| [mix-a-transition-with-waits](mix-a-transition-with-waits.kav) | mix | positive | each `Wait` while a transition runs renders; one after it ends doesn't |
| [script-window-and-system.cases.toml](script-window-and-system.cases.toml) | script | positive, 8 rows | resize, scale and settings, changed or not; `Wait` with nothing running |
| n/a | misuse, fails | | nothing here can be written wrong: the causes are events and writes |

Equal values of every kind, and many clicks that change nothing, are in [perf/equal-values](../../perf/equal-values/README.md). A changed style sheet is left out: see the group's [README](../README.md#not-covered-yet).
