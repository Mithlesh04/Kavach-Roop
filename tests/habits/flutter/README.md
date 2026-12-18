# habits/flutter

What people used to Flutter write with roop. Flutter's layout widgets (`Column`, `Row`, `Padding`, `SizedBox`, `Center`) are CSS here: a `div` with flex, `padding` and `gap` in a sheet or a style. A widget's single `child:` is a `children:` list, `onPressed` is `on_click`, `setState` is a `use_state` handle, and a `TextEditingController` is state given as `value` and written by `on_input`. Each `misuse` case has the code Kavach spec [13.6](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/13-ai-tooling.md#136-errors-that-carry-their-fix) gives it, and a `Fix:`. API [1.4](../../../docs/api/01-elements.md#14-children), [2.3](../../../docs/api/02-styles.md#23-style-sheets-and-classes-the-sheet-tag), [4.3](../../../docs/api/04-state-and-hooks.md#43-use_state).

| Case | Category | Check | About |
|---|---|---|---|
| [misuse-habits.cases.toml](misuse-habits.cases.toml) | misuse | negative, 6 rows | `Column`, `SizedBox`, `child:`, `onPressed`, `padding:`, `mainAxisAlignment` |
| [misuse-set-state](misuse-set-state.kav) | misuse | negative | `setState(() => …)` |
| [misuse-text-editing-controller](misuse-text-editing-controller.kav) | misuse | negative | `TextEditingController` |
| [recipes-column-and-row-to-flex](recipes-column-and-row-to-flex.kav) | recipes | positive | a `Column` holding a `Row` |

Flutter's `Text("Hi")` is left out: the name `Text` may stand for a Kavach type, so the code it gets isn't certain.
