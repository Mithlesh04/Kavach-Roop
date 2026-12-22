# The test corpus

Every way to use every part of the framework, written as small Kavach programs with their expected output. It checks the framework, and it is the dataset that teaches AI models to write apps with it.

**Nothing here has been run.** The framework has no code yet. Expected results come from the [draft API](../docs/api/README.md), the [catalog](../catalog/README.md) and the HTML and CSS standards, never from a run.

| File | Holds |
|---|---|
| [format.md](format.md) | How a case is written: Kavach's usage format, plus what the framework adds |
| [scale.md](scale.md) | How the corpus grows to millions of cases: sources, IDs, tiers, runs, the dataset |

## Groups

| Group | Holds | Item folders |
|---|---|---|
| `elements/` | Every element: defaults, attributes, layout, events, roles, misuse | one per element |
| `components/` | Components, props records and `with`, children and slots, composition | one per behaviour |
| `styles/` | Every CSS property, in its seven dimensions | one per property |
| `sheets/` | Selectors, specificity, the cascade, custom properties, `@media`, `@keyframes`, the `css`, `sheet` and `style` forms | one per selector or at-rule |
| `tw/` | The `tw` tag's utility classes and variants | one per utility family |
| `layout-block/`, `layout-flex/`, `layout-grid/`, `layout-position/`, `layout-overflow/`, `layout-sizing/` | Layout, mostly as matrices checked by the web oracle | one per behaviour |
| `text/` | Inline layout, wrapping, white space, alignment, bidirectional text, overflow | one per behaviour |
| `render/` | The render loop: `wait`, `show`, the root call, when renders happen | one per behaviour |
| `hooks/` | `use_state`, `use_ref`, `use_memo`, `use_effect`, `use_task`, and the rules of hooks | one per hook |
| `state/` | Batching, snapshots, keys and lists, leaving the tree, provided values | one per behaviour |
| `events/` | Every handler, bubbling, stopping, disabled controls | one per handler |
| `input/` | Controlled controls, text editing, the keyboard, composed text | one per control or behaviour |
| `focus/` | Tab order, focus by click and by code, focus across renders | one per behaviour |
| `a11y/` | Roles, names, states, actions, what is left out | one per behaviour |
| `app/` | `roop.open`, the `window` element, menus, the tray, dialogs, drag and drop, system settings, links | one per feature |
| `media/` | Images, video, canvas, fonts | one per element or feature |
| `testing/` | The test app itself: `Do` events and every dump's exact format | one per call |
| `security/` | Text never becomes markup, links, capabilities, panics in handlers and tasks | one per rule |
| `perf/` | Renders and work that must not happen: counts, not timings | one per behaviour |
| `recipes/` | Small real apps written as a developer would: forms, lists, settings, editors, dashboards | one per topic |
| `habits/` | What people used to React, HTML, CSS, Vue, Flutter or SwiftUI write, refused with the fix | one per framework |
| `visual/` | Pixels from the CPU renderer against the web oracle's screenshots | one per area |
| `pixels/` | Exact pixels from the CPU surface, worked out apart | one per area |

Each group has a `README.md` with one row per item folder. Each item folder has a `README.md` with one row per source file, as Kavach's corpus has.
