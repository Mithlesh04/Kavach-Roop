# roop.behaviour.handler-forms

A handler is any function value: a lambda or a named function. A lambda keeps copies of what it uses, so it changes state through a `State` handle, never through a variable ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers), Kavach spec 3.3 and 3.4).

| Case | Category | Check | About |
|---|---|---|---|
| [forms-named-function](forms-named-function.kav) | forms | positive | named functions as `on_click` and `on_key` |
| [forms-function-that-makes-a-handler](forms-function-that-makes-a-handler.kav) | forms | positive | a function that gives a lambda writing to a `State` |
| [misuse-change-outside-variable](misuse-change-outside-variable.kav) | misuse | warning | `count += 1` in a lambda changes only its copy |
