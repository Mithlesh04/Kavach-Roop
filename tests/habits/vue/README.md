# habits/vue

What people used to Vue write with roop. Vue's template directives (`v-if`, `v-for`, `v-show`, `v-model`, `v-html`, `@click`, `:class`) are plain Kavach here: `if`, `map`, the `hidden` attribute, `value` with `on_input`, elements, `on_click`, and a `String` class. Vue's `ref` and `reactive` are `use_state` handles, read with `get()` and changed with `set` and `update`. Each `misuse` case has the code Kavach spec [13.6](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/13-ai-tooling.md#136-errors-that-carry-their-fix) gives it, and a `Fix:`. API [1.4](../../../docs/api/01-elements.md#14-children), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [5.3](../../../docs/api/05-events-and-input.md#53-form-controls).

| Case | Category | Check | About |
|---|---|---|---|
| [misuse-habits.cases.toml](misuse-habits.cases.toml) | misuse | negative, 5 rows | `v-if`, `v-show`, `v-html`, `:class` as an object, `@click` |
| [misuse-ref-value](misuse-ref-value.kav) | misuse | negative | `count.value` |
| [misuse-reactive-field-assign](misuse-reactive-field-assign.kav) | misuse | negative | `form.city = v` on a reactive object |
| [misuse-v-model](misuse-v-model.kav) | misuse | negative | `v-model` |
| [recipes-v-for-to-map](recipes-v-for-to-map.kav) | recipes | positive | `v-for` becomes `map` |
| [recipes-computed-to-use-memo](recipes-computed-to-use-memo.kav) | recipes | positive | `computed` becomes `use_memo` |

`watch` is `use_effect` with the watched value as its inputs: [recipes/keyboard-shortcuts/recipes-checked-item-with-effect](../../recipes/keyboard-shortcuts/recipes-checked-item-with-effect.kav).
