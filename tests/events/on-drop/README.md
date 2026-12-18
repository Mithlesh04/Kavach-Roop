# roop.handler.on_drop

`on_drop: fn([roop.Dropped])` is called when files or text are dropped on the element, with `type Dropped = File(path: String) | Text(value: String)` ([API 5.1](../../../docs/api/05-events-and-input.md#51-handlers), [API 6.5](../../../docs/api/06-app-and-desktop.md#65-drag-and-drop)). `Do.Drop` plays a drop in a test. The `:drop-target` selector and `drag_source` belong to the `app/` group.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-drop-a-file](basic-drop-a-file.kav) | basic | positive | one file, its path |
| [inputs-what-is-dropped.cases.toml](inputs-what-is-dropped.cases.toml) | inputs | positive, 5 rows | text, several files, both, Unicode paths, a drop on a child |
| [misuse-one-path](misuse-one-path.kav) | misuse | negative | a handler that takes one `String` |
