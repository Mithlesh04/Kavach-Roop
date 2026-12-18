# Drag and drop

`on_drop: fn([roop.Dropped])` on any element takes files and text dropped from other apps, `type Dropped = File(path: String) | Text(value: String)`. While something is dragged over it, the element matches `:drop-target` ([API 6.5](../../../docs/api/06-app-and-desktop.md#65-drag-and-drop)). Scripts drop with `Do.Drop(target: target, items: items)`.

| Case | Category | Check | About |
|---|---|---|---|
| [basic-file-and-text](basic-file-and-text.kav) | basic | positive | a file and a text, in order |
| [events-bubbles-to-parent](events-bubbles-to-parent.kav) | events | positive | a drop on a child reaches the parent's `on_drop` |
| [states-drop-target-only-while-dragging](states-drop-target-only-while-dragging.kav) | states | positive | `:drop-target` is taken by a sheet and doesn't match at rest |
| [misuse-handler-takes-a-path](misuse-handler-takes-a-path.kav) | misuse | negative | the handler takes a list of `Dropped`, not a `String` |
| [states-drop-target-while-dragging-over](states-drop-target-while-dragging-over.kav) | states | positive | `Do.DragOver` makes `:drop-target` match; the drop ends it |
| [basic-drag-out](basic-drag-out.kav) | basic | positive | `Do.DragOut` drags a `drag_source`'s data out; `app.dragged_out()` lists it |
