# Panics are contained

A panic in a handler is caught by the framework, printed on standard error as `roop: panic in on_click of <path>: <message>`, and the program goes on; the state writes the handler queued before the panic are dropped ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers)). A panic in an effect or a `use_interval` run is printed the same way, with the hook's name. A panic inside `use_task`'s work is contained by its task and becomes `Load.Panicked(message: message)`, whatever its error type ([API 4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks)). So one broken handler can't take a person's other work down with it.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-handler-panic-program-goes-on](basic-handler-panic-program-goes-on.kav) | basic | positive, stderr | the panic is printed and the next handler runs |
| [edges-writes-before-the-panic-dropped](edges-writes-before-the-panic-dropped.kav) | edges | positive, stderr | a write queued before the panic is dropped |
| [fails-task-panic-becomes-panicked](fails-task-panic-becomes-panicked.kav) | fails | positive | a task's panic is `Load.Panicked` with its message |
| [fails-effect-panic-program-goes-on](fails-effect-panic-program-goes-on.kav) | fails | positive, stderr | an effect's panic is printed with `use_effect` and the path; the app goes on |
