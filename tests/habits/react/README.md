# habits/react

What people used to React write with roop. Each `misuse` case is refused with the code Kavach spec [13.6](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/13-ai-tooling.md#136-errors-that-carry-their-fix) gives it, or runs and does something the React developer didn't expect, and its `Fix:` is the roop way. Each `recipes` case is a common React pattern written with roop.

Much carries over: components are functions, state lives in hooks with React's names in snake case (`use_state`, `use_effect`, `use_memo`), writes are queued and batched as in React, and `key` keeps a row's state. What differs: a hook's rules are checked when compiling, `use_state` gives one handle, handlers are snake case, styles are `css` literals, and text goes in through `text(...)`.

| Case | Category | Check | About |
|---|---|---|---|
| [misuse-habits.cases.toml](misuse-habits.cases.toml) | misuse | negative, 10 rows | `className`, `onClick`, `style={{…}}`, a string child, `dangerouslySetInnerHTML`, a list for `<>`, `key` on an element, `e.target.value`, `cond && <p/>`, `onClick={save()}` |
| [misuse-use-state-pair](misuse-use-state-pair.kav) | misuse | negative | `const [count, setCount] = useState(0)` |
| [misuse-set-three-times](misuse-set-three-times.kav) | misuse | positive (wrong result) | three `set(get() + 1)` add 1 |
| [misuse-hook-in-map](misuse-hook-in-map.kav) | misuse | negative | rows with state made in `map` |
| [misuse-hook-under-if](misuse-hook-under-if.kav) | misuse | negative | `use_state` under an `if` |
| [misuse-root-without-key](misuse-root-without-key.kav) | misuse | negative | `app.show(counter())` in the loop |
| [misuse-key-on-a-stateless-root](misuse-key-on-a-stateless-root.kav) | misuse | negative | `key:` on a root that keeps no state |
| [misuse-effect-dependency-array](misuse-effect-dependency-array.kav) | misuse | negative | `useEffect(fn, [deps])` order |
| [misuse-write-state-while-rendering](misuse-write-state-while-rendering.kav) | misuse | failure | a write in the body is a panic |
| [misuse-on-change-per-key](misuse-on-change-per-key.kav) | misuse | positive (wrong result) | `on_change` doesn't fire per key |
| [misuse-tailwind-in-class](misuse-tailwind-in-class.kav) | misuse | warning (run time) | Tailwind names in `class:` |
| [misuse-on-submit-prevent-default](misuse-on-submit-prevent-default.kav) | misuse | negative | `onSubmit={e => e.preventDefault()}`: `on_submit` takes no event |
| [recipes-fetch-in-effect-to-use-task](recipes-fetch-in-effect-to-use-task.kav) | recipes | positive | fetch in an effect becomes `use_task` |
| [recipes-children-prop](recipes-children-prop.kav) | recipes | positive | `props.children` and a named slot |

Context (`useContext`) is Kavach's `provide`: [recipes/theme-provide](../../recipes/theme-provide/README.md). Props spread is `with`: [recipes/form-record](../../recipes/form-record/README.md).
