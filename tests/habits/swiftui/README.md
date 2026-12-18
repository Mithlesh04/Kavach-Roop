# habits/swiftui

What people used to SwiftUI write with roop. SwiftUI's stacks are CSS flex, its modifiers (`.padding()`, `.foregroundColor`) are CSS in a style or a sheet, `@State` is a `use_state` handle, a `$binding` is `value` with `on_input`, `Button(action:)` is `on_click`, and `.environment` is Kavach's `provide`. Each `misuse` case has the code Kavach spec [13.6](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/13-ai-tooling.md#136-errors-that-carry-their-fix) gives it, and a `Fix:`. API [2.1](../../../docs/api/02-styles.md#21-a-style-for-one-element-the-css-tag), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state), [4.8](../../../docs/api/04-state-and-hooks.md#48-provided-values), [5.3](../../../docs/api/05-events-and-input.md#53-form-controls).

| Case | Category | Check | About |
|---|---|---|---|
| [misuse-habits.cases.toml](misuse-habits.cases.toml) | misuse | negative, 5 rows | `VStack`, `.padding()`, `.foregroundColor`, `Button(action:)`, `.onAppear` |
| [misuse-state-property-wrapper](misuse-state-property-wrapper.kav) | misuse | negative | `@State var count = 0` |
| [misuse-text-field-binding](misuse-text-field-binding.kav) | misuse | negative | `TextField(text: $name)` |
| [recipes-environment-to-provide](recipes-environment-to-provide.kav) | recipes | positive | `.environment` becomes `provide` |

SwiftUI's `Text("Hi")` is left out, as in [habits/flutter](../flutter/README.md): the name `Text` may stand for a Kavach type.
