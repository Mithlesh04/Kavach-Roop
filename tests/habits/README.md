# habits

What developers coming from other UI frameworks write with roop, and the roop way. One folder per framework. Each `misuse` case is code a developer from there really writes: it is refused while compiling with the code Kavach spec [13.6](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/13-ai-tooling.md#136-errors-that-carry-their-fix) gives it (a `css` or `sheet` problem as `literal/<kind>`, API 2.1), or it runs and does something the developer didn't expect, and its `Fix:` is the roop way. Each `recipes` case is a common pattern from that framework, written with roop. The format is the Kavach corpus's [habits](https://github.com/Mithlesh04/kavach/blob/main/tests/usage/habits/README.md) group, with the `Item:` `roop.habits.<framework>`.

A habit gets a case only where the API or Kavach's spec says how it is refused or what it does. **Nothing here has been run.**

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [react](react/README.md) | misuse, recipes | 23 (10 table rows) | `className`, `onClick`, style objects, string children, `useState` pairs, batching, hooks in `map` and under `if`, the root's key, `useEffect` order, writes while rendering, `onChange`, `onSubmit` with `preventDefault` |
| [html](html/README.md) | misuse, recipes | 18 (14 table rows) | `type` and `for` (Kavach keywords), typed attributes, `alt`, `table`, `center`, duplicate ids, `innerHTML`, links, a button in a form submits |
| [css](css/README.md) | misuse, recipes | 20 (15 table rows) | floats, tables, `!important`, `@import`, `@font-face`, units, sibling selectors, `@container`, a sheet over lines, a misspelt class, centering, clashing `tw` utilities |
| [vue](vue/README.md) | misuse, recipes | 10 (5 table rows) | `v-if`, `v-show`, `v-html`, `v-model`, `:class`, `@click`, `.value`, reactive fields, `v-for`, `computed` |
| [svelte](svelte/README.md) | misuse, recipes | 6 | a reactive `let`, `$:`, stores, `onMount`, `bind:value` |
| [flutter](flutter/README.md) | misuse, recipes | 9 (6 table rows) | `Column`, `SizedBox`, `child:`, `onPressed`, padding, `setState`, `TextEditingController` |
| [swiftui](swiftui/README.md) | misuse, recipes | 8 (5 table rows) | `VStack`, modifiers, `Button(action:)`, `@State`, `$binding`, `.environment` |

## Which code a habit gets

| Habit | Code | Source |
|---|---|---|
| An attribute or argument the element or hook doesn't have (`className`, `onClick`, `v_if`, `child`, `action`, `key:` on a plain call) | `arguments` | API 1.1, Kavach 3.11 |
| A value of the wrong type (a dict for `style` or `class`, a string child, `"checked"`, a list where a node goes, `cond and <node>`, a handler taking an event where `fn()` is wanted) | `type-mismatch` | API 1.2, Kavach 13.6 |
| A name Kavach and roop don't have (`Column`, `VStack`, `writable`, `onMount`, `setState`, `table`) | `unknown-name` | Kavach 1.4 |
| A field or method a type doesn't have (`.value`, `e.target`, `.padding()`) | `no-field`, `no-method` | Kavach 13.6 |
| A hook under `if`, in a lambda, or called in the loop without a key | `wrong-place` | Kavach 3.11 |
| A call that gives nothing, passed as a handler (`onClick={save()}`) | `no-value` | Kavach 13.6 |
| A change to what isn't a variable (`state.get().field = v`) | `cannot-change` | Kavach 13.6 |
| Text Kavach can't read (`@State`, `$:`, `@click`, `type:` and `for:` as argument names) | `syntax` | Kavach 1.6 |
| A CSS problem | `literal/<kind>` | API 2.1, 2.3, 2.5 |
| A change inside a lambda to an outside `let` (Svelte's reactive `let`) | warning `check` | Kavach 3.3 |

## Open questions

- **`type:` and `for:` as argument names** (Kavach 1.6): the spec says a keyword used as a name is an error but gives no code; the cases say `syntax`, as today's parser reads `type:` as a misplaced argument.
- **`useEffect(fn, [deps])`**: the first argument fails twice (a function can't be compared, Kavach 2.16, and a list isn't a function). The case marks the line `type-mismatch`; which code the `==` rule gets is not in 13.6's table.
- **`width: 10`**: `css-bad-value` or `css-bad-unit`; the catalog's `bad` field for each length property settles it.
- **`Text("…")`** (Flutter, SwiftUI): left out until it is known whether `Text` names a Kavach type.