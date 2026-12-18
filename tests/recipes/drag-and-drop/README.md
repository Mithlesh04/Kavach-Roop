# recipes/drag-and-drop

A drop zone for files: `on_drop: fn([roop.Dropped])` on any element gets what is dropped, `File(path)` or `Text(value)`, and a `match` keeps the files. The paths are made up; a test app never reads them. API [6.5](../../../docs/api/06-app-and-desktop.md#65-drag-and-drop), [9.2](../../../docs/api/09-testing.md#92-scripted-events-do).

| Case | Category | Check | About |
|---|---|---|---|
| [recipes-drop-two-files](recipes-drop-two-files.kav) | recipes | positive | two files, listed in order |
| [recipes-text-dropped-is-left-out](recipes-text-dropped-is-left-out.kav) | recipes | positive | text in a drop is not a file |
| [recipes-second-drop-appends](recipes-second-drop-appends.kav) | recipes | positive | a second drop adds; Remove takes one out |
