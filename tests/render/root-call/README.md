# roop.behaviour.root-call

The program owns the loop: `while app.wait() { app.show(counter(key: "root")) }`. A root that calls a hook, itself or through a child, is a hook (Kavach spec [3.11](https://github.com/Mithlesh04/kavach/blob/main/docs/spec/03-functions.md#311-hooks)), and a hook called in a loop needs a key, so the stateful root is always shown with `key:`. The key gives it the same id on every pass, so its state lasts. A root that calls no hook takes no key. API [4.1](../../../docs/api/04-state-and-hooks.md#41-the-render-loop).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-stateful-root-with-a-key](basic-stateful-root-with-a-key.kav) | basic | positive | `counter(key: "root")` keeps its count |
| [forms.cases.toml](forms.cases.toml) | forms | positive, 5 rows | a `String`, an `Int`, a negative `Int`, `""`, Unicode text as the key |
| [edges-a-new-key-each-pass](edges-a-new-key-each-pass.kav) | edges | positive | a key that changes every pass starts the state again |
| [misuse-stateful-root-without-a-key](misuse-stateful-root-without-a-key.kav) | misuse | negative | no key: `wrong-place` |
| [misuse-a-stateful-child-makes-the-root-a-hook](misuse-a-stateful-child-makes-the-root-a-hook.kav) | misuse | negative | a stateless-looking root with a stateful child |
| [misuse-key-on-a-stateless-root](misuse-key-on-a-stateless-root.kav) | misuse | negative | `key:` on a plain function: `arguments` |
| [misuse-a-bool-key](misuse-a-bool-key.kav) | misuse | negative | a `Bool` key: `type-mismatch` |
| n/a | stages | | where a hook may be called is checked when compiling, the same at every stage |

The other places a hook is refused are in [hooks/rules](../../hooks/rules/README.md).
