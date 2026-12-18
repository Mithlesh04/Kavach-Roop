# roop.behaviour.leaving-the-tree

After each `show`, the state of every hook id the render didn't reach is dropped, and its effects' cleanups run. A component that comes back later starts from `first` again. When `wait` gives `false` (a test app's script ended), every remaining effect's cleanup runs, children before parents. A component left out under `if` is called with a key there, as Kavach's rules of hooks ask. API [4.7](../../../docs/api/04-state-and-hooks.md#47-leaving-the-tree), [4.5](../../../docs/api/04-state-and-hooks.md#45-effects-and-tasks).

| Case | Category | Check | About |
|---|---|---|---|
| [basic-cleanup-when-it-leaves](basic-cleanup-when-it-leaves.kav) | basic | positive | the cleanup runs when the panel is left out |
| [edges-coming-back-starts-fresh](edges-coming-back-starts-fresh.kav) | edges | positive | out and back in: the count is 0 again |
| [root-call: edges-a-new-key-each-pass](../../render/root-call/edges-a-new-key-each-pass.kav) | edges | positive | a new key is a new id, so the old state is dropped |
| [keys: script-the-list-changes](../keys/script-the-list-changes.cases.toml) | script | positive | a removed row's state is dropped |
| [script-cleanup-when-the-script-ends](script-cleanup-when-the-script-ends.kav) | script | positive | the script ends: cleanups of the effects still there, children first |
| n/a | misuse, fails | | leaving the tree is never wrong code |
