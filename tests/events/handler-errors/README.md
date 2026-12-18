# roop.behaviour.handler-errors

Every handler type is a function that can't fail, so a handler that can fail is a compile error: handle the error inside it ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers)). A function that can fail fits only a function type that says so (Kavach spec 3.4), and a `try` inside a lambda belongs to the lambda (Kavach spec 3.3).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-handle-inside](basic-handle-inside.kav) | basic | positive | `catch` inside the handler, the result shown through a state |
| [misuse-try-in-lambda](misuse-try-in-lambda.kav) | misuse | negative | `try` in the lambda makes it fail |
| [misuse-failing-named-function](misuse-failing-named-function.kav) | misuse | negative | a named function with `!` as `on_click` |
