# roop.behaviour.call-places

The state a hook keeps belongs to its call's id. Ids come from where the call is written and, through hooks that call hooks, from where each component is called, so two `counter()` calls in one list have two counts. API [4.2](../../../docs/api/04-state-and-hooks.md#42-hooks); Kavach spec [3.11](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/03-functions.md#311-hooks) (the ids).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-two-calls-two-states](basic-two-calls-two-states.kav) | basic | positive | two calls in one list |
| [nest-one-place-two-parents](nest-one-place-two-parents.kav) | nest | positive | one call place inside a parent called twice |
| [keys](../keys/README.md) | places | positive | one place in a loop, told apart by keys |
| n/a | misuse, fails | | every place gets its own id; nothing can be written wrong here |
