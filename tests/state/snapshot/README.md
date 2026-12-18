# roop.behaviour.snapshot

`state.get()` gives the value at this render: writes made since don't change it until the next render, in a handler or an effect alike. `update`'s change, applied before the next render, gets the value the writes queued before it give. A `Ref`'s `set`, by contrast, is seen at once. API [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [4.4](../../../docs/api/04-state-and-hooks.md#44-use_ref).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-get-after-set-in-a-handler](basic-get-after-set-in-a-handler.kav) | basic | positive | `set(5)`, then `get()` gives 0 |
| [edges-update-sees-queued-writes](edges-update-sees-queued-writes.kav) | edges | positive | `set(5)`, then `update`'s change gets 5 |
| [mix-an-effect-reads-its-render](mix-an-effect-reads-its-render.kav) | mix | positive | an effect's `get` after its own updates |
| [use-ref: mix-ref-and-state-in-one-handler](../../hooks/use-ref/mix-ref-and-state-in-one-handler.kav) | mix | positive | a ref sees its `set` at once, a state doesn't |
| n/a | misuse, fails | | reading the snapshot is never wrong code |

Many writes in one handler are in [batching](../batching/README.md).
