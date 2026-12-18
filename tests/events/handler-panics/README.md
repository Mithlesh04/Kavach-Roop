# roop.behaviour.handler-panics

A panic in a handler is caught by the framework and printed on standard error as `roop: panic in on_click of body > div > button#save: <message>`, and the program goes on; the state writes the handler queued before the panic are dropped ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers)).

| Case | Category | Check | About |
|---|---|---|---|
| [fails-writes-dropped](fails-writes-dropped.kav) | fails | failure | the dropped write never shows; later clicks count |
| [fails-change-handler-panics](fails-change-handler-panics.kav) | fails | failure | an `on_change` that panics keeps the earlier saved value |
| [fails-next-event-still-plays](fails-next-event-still-plays.kav) | fails | failure | the next scripted event still plays, and the loop ends normally |
