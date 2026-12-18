# habits/svelte

What people used to Svelte write with roop. Svelte makes a component's `let` reactive and has `$:` statements, stores and `bind:`; roop is explicit: state is a `use_state` handle, a value worked out from state is a plain `const` in the body (the body runs on every render), stores are state passed down or `provide`, and a field takes `value` with `on_input`. Each `misuse` case has the code Kavach spec [13.6](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/13-ai-tooling.md#136-errors-that-carry-their-fix) gives it, or the warning, and a `Fix:`. API [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks), [5.3](../../../docs/api/05-events-and-input.md#53-form-controls).

| Case | Category | Check | About |
|---|---|---|---|
| [misuse-reactive-let](misuse-reactive-let.kav) | misuse | warning, then a wrong result | a `let` changed in a handler; the count stays 0 |
| [misuse-dollar-reactive-statement](misuse-dollar-reactive-statement.kav) | misuse | negative | `$: doubled = …` |
| [misuse-writable-store](misuse-writable-store.kav) | misuse | negative | `writable(0)` |
| [misuse-on-mount](misuse-on-mount.kav) | misuse | negative | `onMount(...)` |
| [misuse-bind-value](misuse-bind-value.kav) | misuse | negative | `bind:value` |
| [recipes-on-mount-to-effect](recipes-on-mount-to-effect.kav) | recipes | positive | `onMount` becomes `use_effect(0, …)` |
