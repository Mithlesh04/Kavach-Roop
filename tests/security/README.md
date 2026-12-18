# security

What keeps an app safe when its text, class names and links come from people: text is never markup, links never open by themselves, the package can't reach what it wasn't granted, panics stay where they happen, and class names can only pick among the program's own sheets.

| Item or file | Category or dimension | Cases | About |
|---|---|---|---|
| [text-never-markup](text-never-markup/README.md) | `roop.text` | 4 files, 26 cases | hostile strings shown exactly, in `app.text()` and in screen-reader names |
| [links-never-open](links-never-open/README.md) | `a`, `on_link` | 2 files, 8 cases | only a click or Enter opens a link |
| [capabilities](capabilities/README.md) | the `roop` package's capabilities | 2, and 3 linked | a test app needs nothing, `src` isn't a path |
| [panics-contained](panics-contained/README.md) | handlers, effects and tasks | 4 | a handler's panic, its dropped writes, an effect's panic, a task's panic |
| [class-names](class-names/README.md) | `class` from user input | 1 file, 8 cases | names no sheet has add no style |
