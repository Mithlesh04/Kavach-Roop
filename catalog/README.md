# The catalog

Facts written once, as data. The API pages point here; test tables and matrices take their rows and axes from here (`from = "<file>"`, [tests/format.md](../tests/format.md#axes-from-the-catalog)). A fact is never copied into a case: a case names the catalog entry, so a change here reaches every case that uses it.

Every file is TOML, `schema = 1`, and no longer than 500 lines: a file that grows is split by topic (`styles-layout.toml`, `styles-text.toml`), and a matrix names the group, `from = "styles-*"`.

| File | One entry per | Fields |
|---|---|---|
| `elements-*.toml` | Element (`[[element]]`) | `name`, `kind` (`container`, `text`, `inline`, `control`, `void`, `media`, `desktop`), `display` (its default), `ua_style` (the HTML standard's default declarations), `role`, `attrs` (its own attributes: `name:type=default`), `children` (`any`, `inline`, `none`, or a list of element names), `sample` (a short call, as code), `html` (the same element as HTML, for the web oracle) |
| `styles-*.toml` | CSS property (`[[property]]`) | `name`, `area` (`layout`, `box`, `text`, `paint`, `motion`, `interaction`), `values` (each keyword, and each value type: `<length>`, `<percentage>`, `<color>`, `<number>`, `<time>`, …), `initial`, `inherited`, `applies_to`, `animatable`, `spec` (the CSS standard's URL), `samples` (valid values, as CSS text), `bad` (values the checker refuses, each with its kind) |
| `refused.toml` | CSS property, value, selector or at-rule the framework refuses (`[[refused]]`) | `text`, `kind`, `why`, `instead` |
| `selectors.toml` | Selector form (`[[selector]]`) | `form`, `taken` (`true` or `false`), `sample`, `specificity` |
| `units.toml` | Unit (`[[unit]]`) | `name`, `taken`, `sample`, `px_at_16` (its size in px with a 16 px font and a 400 × 300 window, where fixed) |
| `colors.toml` | Colour name (`[[color]]`) | `name`, `rgb` |
| `utilities-*.toml` | Utility class of the `tw` tag (`[[utility]]`) | `name`, `css` (the declarations), `variants` (the prefixes taken) |
| `events.toml` | Handler (`[[handler]]`) and scripted event (`[[do]]`) | handler: `name`, `type`, `on` (elements or `all`), `when`; do: `name`, `fields`, `sample` |
| `keys.toml` | Key (`[[key]]`) | `key` (the DOM's `key`), `code`, `printable`, `default_action` |
| `roles.toml` | Role (`[[role]]`) | `name` (WAI-ARIA), `variant` (`roop.Role`'s), `name_from` (`content`, `author`), `states` |
| `hooks.toml` | Hook (`[[hook]]`) | `name`, `signature`, `renders` (when it causes a render), `sample` |
| `values.toml` | Sample value of a Kavach type, for props (`[[value]]`) | as the Kavach corpus's `tests/usage/values.toml` |

## The elements

The first release has these, and only these. Each is in `elements-<kind>.toml` with its attributes.

| Kind | Elements |
|---|---|
| container | `div`, `section`, `article`, `aside`, `header`, `footer`, `nav`, `main`, `form`, `fieldset`, `ul`, `ol`, `li`, `details`, `summary`, `dialog` |
| text | `p`, `h1`, `h2`, `h3`, `h4`, `h5`, `h6`, `pre`, `blockquote`, `label`, `legend` |
| inline | `span`, `a`, `b`, `strong`, `i`, `em`, `code`, `small`, `mark`, `sub`, `sup`, `kbd` |
| control | `button`, `input`, `textarea`, `select`, `option`, `progress`, `meter` |
| void | `br`, `hr`, `img` |
| media | `video`, `canvas` |
| desktop | `window`, `menu_bar`, `menu`, `menu_item`, `menu_separator`, `context_menu`, `tray`, `drag_source` |
| no box | `text`, `fragment`, `nothing` |

- `main` is never imported, as a program's `fn main` has the same name: write `roop.main(...)`.
- A `sample` field is Kavach code with every call through the package, `roop.div(...)`, and holds no `"` (use backtick templates for text), so a template may put it anywhere, even inside a `css"…"` literal.
- `animatable` is a `Bool`: whether CSS animates the property by computed value.

`input`'s `kind` (HTML's `type`) is one `roop.InputKind` variant: `Text`, `Search`, `Email`, `Password`, `Url`, `Tel`, `Number`, `Checkbox`, `Radio`, `Range`, `Hidden`.

**Status: written, from the HTML, CSS, WAI-ARIA and Tailwind sources, never from a run.** Files are split by topic, so a matrix names the group: `elements-*.toml` (container, text, inline, control with `[[input_type]]` per `roop.InputKind`, media, desktop), `styles-*.toml` (layout, layout-flex-grid, box, box-border, logical, text, paint, motion, interaction; each sample is `{ name, style_value }`, so `{val}` is the CSS text and `{val.style_value}` the `roop.style` form, and the spec's `animation_type` sits beside `animatable`), and `utilities-<family>.toml`, one file per family, read with `rows_from = "utilities-<family>"` (layout, flex, grid, padding, margin, sizing, bg, text-color, typography, borders, effects, interaction; the variants are `[[variant]]` in utilities-layout.toml). Then `refused.toml`, `selectors.toml`, `units.toml`, `colors.toml`, `events.toml`, `keys.toml`, `roles.toml`, `hooks.toml`, and `values.toml` (with a `name` field first, for IDs).
